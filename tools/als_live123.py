#!/usr/bin/env python3
"""Pasa las piezas del .als (ALS_TPL de index.html) de Live 12.4 a Live 12.3.2: los sets hechos con 12.4 no se abren en 12.3.
Uso: python3 tools/als_live123.py   (se puede repetir; solo cambia lo que quede de 12.4)"""
import re, os, json, gzip, base64
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html')
s = open(P, encoding='utf8').read(); m = re.search(r"(ALS_TPL\s*=\s*['\"`])([A-Za-z0-9+/=]+)", s); T = json.loads(gzip.decompress(base64.b64decode(m.group(2))))
def drop(x, tag):   # quita el elemento entero (no se anidan consigo mismos)
    x = re.sub(r'<%s(?: [^<>]*)?/>' % tag, '', x); return re.sub(r'<%s(?: [^<>]*)?>.*?</%s>' % (tag, tag), '', x, flags=re.S)
T['head'] = re.sub(r'<Ableton [^>]*>', '<Ableton MajorVersion="5" MinorVersion="12.0_12300" SchemaChangeCount="1" Creator="Ableton Live 12.3.2" Revision="">', T['head'])
for k in T:
    x = T[k]
    for t in ('AutomationEnvelopesListWrapper', 'UserTempoAutomation', 'ShowLfo', 'Modulation_Morph', 'Modulation_Sixteenth', 'Modulation_SyncedRate', 'Modulation_TimeMode', 'Modulation_Time', 'Modulation_Waveform'): x = drop(x, t)
    x = re.sub(r'(<Freeze Value="false" />)(?!\s*<NeedArrangerRefreeze)(\s*<PostProcessFreezeClips)', r'\1<NeedArrangerRefreeze Value="true" />\2', x) if k in ('pre', 'simPre') else x
    x = re.sub(r'(<LegacyType><LomId Value="0" /><Manual Value="0" /><AutomationTarget Id="[^"]*"><LockEnvelope Value="0" /></AutomationTarget>)(</LegacyType>)', r'\1<MidiControllerRange><Min Value="0" /><Max Value="5" /></MidiControllerRange>\2', x)
    # nombre de pista propio (si no, Live enseña «Drum Rack») y vista Session, que es donde están los clips
    x = x.replace('<EffectiveName Value="@TNAME@" /><UserName Value="" />', '<EffectiveName Value="@TNAME@" /><UserName Value="@TNAME@" />')
    x = x.replace('<SelectedDocumentViewInMainWindow Value="0" />', '<SelectedDocumentViewInMainWindow Value="1" />')
    T[k] = x
b = base64.b64encode(gzip.compress(json.dumps(T, ensure_ascii=False).encode(), 9, mtime=0)).decode()
open(P, 'w', encoding='utf8').write(s[:m.start(2)] + b + s[m.end(2):]); print({k: len(v) for k, v in T.items()})
