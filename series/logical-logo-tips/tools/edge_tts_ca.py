"""Run core/tts/tts_zh.py with edge-tts trusting an extra CA bundle (e.g. a TLS-inspecting proxy).
Verification stays on. Usage: python edge_tts_ca.py <tts_zh.py args...>   (EDGE_CA=/path/ca.pem, default /root/.ccr/ca-bundle.crt)"""
import os, ssl, sys, runpy, certifi
ca = os.environ.get('EDGE_CA', '/root/.ccr/ca-bundle.crt')
ctx = ssl.create_default_context(cafile=certifi.where())
if os.path.exists(ca): ctx.load_verify_locations(cafile=ca)
import edge_tts.network as n, edge_tts.communicate as c
n.SSL_CTX = ctx; c.SSL_CTX = ctx
LIB = os.environ.get('LIB', os.getcwd())
sys.argv = [f'{LIB}/core/tts/tts_zh.py'] + sys.argv[1:]
sys.path.insert(0, f'{LIB}/core/tts')
runpy.run_path(sys.argv[0], run_name='__main__')
