"""Check workbook joins, saved progress, evidence locators and immutable source paths.

Run from a checkout containing the input commits. Pass --probe to test the
external source entries and update search_log/link_checks.csv.
"""
import argparse
import csv
import json
import re
import subprocess
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

from workbook import ROOT, SHEETS, data

URL = re.compile(r'https?://[^\s|；。），]+')
GITHUB = 'github.com'
EXPECTED = '/Colliam-Vermilion/FirstCodex/blob/'
PROBES = ROOT / 'search_log' / 'link_checks.csv'


def records(name):
    header, *rows = data(name)
    return [dict(zip(header, row)) for row in rows]


def git_paths(ref):
    result = subprocess.check_output(
        ['git', '-C', str(ROOT), 'ls-tree', '--full-tree', '-r', '-z', '--name-only', ref]
    )
    return set(result.decode().split('\0'))


def probe(url):
    try:
        request = Request(url, headers={'User-Agent': 'AD-literature-source-audit/1.0'})
        with urlopen(request, timeout=12) as response:
            response.read(128)
            note = '收到响应；该状态未验证入口内容' if response.status != 200 else '入口响应成功；全文状态另核'
            return str(response.status), note
    except HTTPError as exc:
        return str(exc.code), '该请求收到HTTP错误；保留原链接'
    except (URLError, TimeoutError, OSError) as exc:
        return '', '网络请求未成功：' + str(exc)[:140]


def validate(check_external):
    screening = records('screening_265')
    sources = {r['文献ID']: r for r in records('sources')}
    ids = {r['文献ID'] for r in screening}
    assert ids == {i for i, r in sources.items() if r['固定队列'] == '是'}
    state = json.loads((ROOT / 'progress.json').read_text())
    progress = {r['id']: r for r in state['记录']}
    assert set(progress) == ids and len(ids) == len(screening) == 265
    assert Counter(r['本轮深度'] for r in screening) == state['统计']['初筛深度互斥']
    for row in screening:
        assert progress[row['文献ID']]['深度'] == row['本轮深度'], row['文献ID']
    claims = records('claims')
    assert all(r['来源'] and r['原文定位'] and r['阅读依据'] for r in claims)
    assert len(claims) == state['统计']['逐项证据']
    assert len({r['实验或比较键'] for r in claims}) == state['统计']['本轮证据表内比较键']
    assert len({r['文献ID'] for r in claims}) == state['统计']['有逐项证据的文献']
    assert len(sources) == state['统计']['来源记录']
    assert len(records('review_overlap')) == state['统计']['综述行']
    assert len(records('pending')) == state['统计']['未决问题']
    for row in records('study_links'):
        assert not row['相关文献ID'] or row['相关文献ID'] in sources, row
    urls = set()
    for _, name in SHEETS:
        for row in records(name):
            if '文献ID' in row:
                assert row['文献ID'] in sources, row['文献ID']
            for val in row.values():
                urls.update(URL.findall(val))

    paths = {}
    external = []
    for url in sorted(urls):
        parts = urlsplit(url)
        if parts.hostname != GITHUB:
            external.append(url)
            continue
        assert parts.path.startswith(EXPECTED), url
        ref, path = unquote(parts.path[len(EXPECTED):]).split('/', 1)
        if ref not in paths:
            paths[ref] = git_paths(ref)
        assert path in paths[ref], url

    if check_external:
        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(probe, external))
        with PROBES.open('w', encoding='utf-8-sig', newline='') as out:
            writer = csv.writer(out, lineterminator='\n')
            writer.writerow(['来源链接', 'HTTP状态', '入口检查结果', '补核入口', '补核状态'])
            for url, (status, note) in zip(external, results):
                alternate = ''
                if status != '200' and url.startswith('https://doi.org/'):
                    alternate = url.replace('https://doi.org/', 'https://api.crossref.org/works/')
                if status != '200' and url.startswith('https://openalex.org/'):
                    alternate = url.replace('https://openalex.org/', 'https://api.openalex.org/works/')
                alt_status = probe(alternate)[0] if alternate else ''
                writer.writerow([url, status, note, alternate, alt_status])
    print(f'{len(urls)-len(external)} immutable paths checked, {len(external)} external entries')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--probe', action='store_true')
    validate(parser.parse_args().probe)
