"""Opt-in, bounded GET clients. Public IDs/queries only; no sequence submission API."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from arf import VERSION, digest, normalize_doi

HOSTS = {"api.crossref.org", "www.ebi.ac.uk", "eutils.ncbi.nlm.nih.gov"}
MAX_BYTES = 8 * 1024 * 1024


class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urllib.parse.urlsplit(newurl)
        if parsed.scheme != "https" or parsed.hostname not in HOSTS or parsed.username or parsed.password or parsed.port not in (None,443):
            raise ValueError("redirect outside public service allowlist")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class PublicClient:
    """Sequential <=1/s within this process; no retries or parallel requests."""
    def __init__(self, enabled=False, opener=None, clock=time.monotonic, sleep=time.sleep):
        self.enabled, self.opener = enabled, opener or urllib.request.build_opener(SafeRedirect())
        self.clock, self.sleep, self.last = clock, sleep, None

    def get(self, url):
        if not self.enabled:
            raise ValueError("network disabled; explicitly supply --allow-network for authorized public queries")
        parsed = urllib.parse.urlsplit(url)
        if parsed.scheme != "https" or parsed.hostname not in HOSTS or parsed.username or parsed.password or parsed.port not in (None,443):
            raise ValueError("unapproved endpoint")
        if self.last is not None:
            self.sleep(max(0, 1.0 - (self.clock()-self.last)))
        self.last = self.clock()
        request = urllib.request.Request(url, headers={"User-Agent":f"ARF/{VERSION} (public scientific metadata client)",
                                                      "Accept":"application/json, text/plain;q=0.9"})
        safe_query = [(k, "REDACTED" if k in {"email", "mailto", "api_key"} else v)
                      for k,v in urllib.parse.parse_qsl(parsed.query)]
        safe_url = urllib.parse.urlunsplit(parsed._replace(query=urllib.parse.urlencode(safe_query)))
        provenance = {"url":safe_url,"retrieved_at":dt.datetime.now(dt.timezone.utc).isoformat(),
                      "framework_version":VERSION,"request_method":"GET","max_bytes":MAX_BYTES}
        try:
            with self.opener.open(request, timeout=20) as response:
                content = response.read(MAX_BYTES+1)
                if len(content)>MAX_BYTES:
                    return {**provenance,"status":"RESPONSE_TOO_LARGE"}
                return {**provenance,"status":"RETRIEVED","response_sha256":digest(content),
                        "content_type":response.headers.get("Content-Type", ""),
                        "rate_limit_remaining":response.headers.get("X-Rate-Limit-Remaining"),
                        "body":content.decode("utf-8")}
        except urllib.error.HTTPError as exc:
            return {**provenance,"status":"NOT_FOUND_IN_SERVICE" if exc.code==404 else "RATE_LIMITED" if exc.code==429 else "HTTP_ERROR",
                    "http_status":exc.code,"retry_after":exc.headers.get("Retry-After") if exc.headers else None,
                    "limitation":"No automatic retry. Service absence is not proof a DOI is fabricated."}
        except (urllib.error.URLError,TimeoutError,UnicodeError,OSError) as exc:
            return {**provenance,"status":"LOOKUP_FAILED","error_type":type(exc).__name__}


def retrieve(client, service, value, email=None, page_size=25, cursor="*"):
    if service=="doi":
        identifier = normalize_doi(value)
        response = client.get("https://api.crossref.org/works/"+urllib.parse.quote(identifier,safe=""))
        if response["status"]=="RETRIEVED":
            try:
                record = json.loads(response["body"])["message"]
                if normalize_doi(record["DOI"]) != identifier:
                    response["status"]="IDENTIFIER_MISMATCH"
                response["metadata"]=record
                response["limitation"]="Metadata only; compare claimed title/authors/date and independently assess claim support."
            except (KeyError,TypeError,ValueError):
                response["status"]="INVALID_RESPONSE"
        return response
    if service=="literature":
        if not isinstance(value,str) or not value.strip() or len(value)>2000:
            raise ValueError("public query must be nonempty and <=2000 characters")
        if not 1<=page_size<=100:
            raise ValueError("page_size must be 1..100")
        query=urllib.parse.urlencode({"query":value,"format":"json","resultType":"core","pageSize":page_size,"cursorMark":cursor})
        response=client.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+query)
        if response["status"]=="RETRIEVED":
            try:
                payload=json.loads(response["body"])
                records=payload["resultList"]["result"]
                count=payload["hitCount"]
                next_cursor=payload.get("nextCursorMark")
                if not isinstance(records,list) or any(not isinstance(record,dict) for record in records) or type(count) is not int or count<0 or (next_cursor is not None and not isinstance(next_cursor,str)):
                    raise ValueError("invalid literature response shape")
                response.update({"records":payload["resultList"]["result"],"hit_count":payload["hitCount"],
                                 "next_cursor":payload.get("nextCursorMark"),"page_size":page_size,
                                 "single_page_only":True,"query":value,
                                 "limitation":"One page, not exhaustive systematic-review retrieval; pass next cursor explicitly."})
            except (KeyError,TypeError,ValueError):
                response["status"]="INVALID_RESPONSE"
        return response
    if service=="accession":
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*\.[0-9]+",value):
            raise ValueError("one versioned public nucleotide accession required")
        if not email or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+",email):
            raise ValueError("NCBI requests require your explicitly supplied contact --email; it is sent to NCBI and redacted in provenance")
        query=urllib.parse.urlencode({"db":"nuccore","id":value,"rettype":"gb","retmode":"text","tool":"AcademicResearchFramework","email":email})
        response=client.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"+query)
        if response["status"]=="RETRIEVED":
            found=re.findall(r"^VERSION\s+(\S+)",response["body"],re.M)
            response["requested_accession"],response["retrieved_accessions"]=value,found
            if found != [value]:
                response["status"]="IDENTIFIER_MISMATCH" if found else "INVALID_RESPONSE"
            response["limitation"]="Exact record/version retrieval only. Species, CDS annotation, code and suitability need review."
        return response
    raise ValueError("unknown service")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("service",choices=["doi","literature","accession"])
    p.add_argument("value",help="public DOI, authorized public search, or nucleotide accession.version")
    p.add_argument("--allow-network",action="store_true")
    p.add_argument("--email")
    p.add_argument("--page-size",type=int,default=25)
    p.add_argument("--cursor",default="*")
    p.add_argument("--output",type=Path,required=True,help="new JSON path; existing files never overwritten")
    args=p.parse_args()
    if args.output.exists():
        p.error("output already exists")
    try:
        response=retrieve(PublicClient(args.allow_network),args.service,args.value,args.email,args.page_size,args.cursor)
        with args.output.open("x",encoding="utf-8",newline="\n") as handle:
            json.dump(response,handle,indent=2,ensure_ascii=False)
            handle.write("\n")
        print(json.dumps({"status":response["status"],"output":str(args.output)}))
        return 0 if response["status"]=="RETRIEVED" else 1
    except (ValueError,OSError) as exc:
        p.error(str(exc))


if __name__=="__main__":
    raise SystemExit(main())
