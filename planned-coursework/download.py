#!/usr/bin/env python3
"""Fetch public course materials locally: python3 planned-coursework/download.py"""
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen
import re
import subprocess
import zipfile

root = Path.home() / "Documents" / "School-course-materials"
root.mkdir(parents=True, exist_ok=True)
readme = Path(__file__).with_name("README.md").read_text()
sources = dict()
for line in readme.splitlines():
    if line.startswith(("- [ ]", "- [x]")):
        for name, url in re.findall(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", line):
            sources.setdefault(url, name)

manual_hosts = {
    "learn.mit.edu", "nptel.ac.in", "pll.harvard.edu",
    "www.w3.org", "protege.stanford.edu", "www.processmining.org",
}
wget = ["wget", "--timeout=25", "--tries=2"]
with (root / "sources.tsv").open("w") as report:
    report.write("source\turl\tstatus\n")
    for url, name in sources.items():
        p = urlsplit(url)
        folder = root / (p.netloc + p.path.rstrip("/")).replace("/", "__")
        folder.mkdir(exist_ok=True)
        (folder / "SOURCE.txt").write_text(url + "\n")
        status = "incomplete"
        print(name, flush=True)
        try:
            if (folder / ".archive-extracted").exists():
                status = "archive extracted"
            elif p.netloc == "ocw.mit.edu" and p.path.startswith("/courses/"):
                page = url.rstrip("/") + "/download/"
                with urlopen(page, timeout=25) as response:
                    html = response.read().decode("utf-8", errors="replace")
                links = re.findall(r'href=["\']([^"\']+\.zip(?:\?[^"\']*)?)["\']', html, re.I)
                archives = [urljoin(page, link) for link in links]
                base = url.rstrip("/") + "/"
                archive_url = next(a for a in archives if a.startswith(base))
                archive = folder / "course.zip"
                subprocess.run(wget + ["-O", str(archive), archive_url], check=True)
                with zipfile.ZipFile(archive) as package:
                    package.extractall(folder)
                archive.unlink()
                (folder / ".archive-extracted").touch()
                status = "archive extracted"
            elif p.netloc in manual_hosts:
                status = "manual download; see source"
            else:
                # Limited crawl of public pages and linked files, not a full-site mirror.
                result = subprocess.run(wget + [
                    "--recursive", "--level=2", "--no-parent",
                    "--wait=1", "--random-wait", "--quota=200m",
                    "--convert-links", "--adjust-extension",
                    "--reject=mp4,webm,mov,mp3,m4a,avi",
                    "--directory-prefix=" + str(folder), url,
                ])
                status = "public crawl; verify coverage" if result.returncode == 0 else "partial crawl; verify coverage"
        except (OSError, ValueError, StopIteration, subprocess.SubprocessError, zipfile.BadZipFile) as error:
            status = "failed: " + str(error).replace("\t", " ").replace("\n", " ")
        report.write(f"{name}\t{url}\t{status}\n")
        report.flush()
print(root / "sources.tsv")
