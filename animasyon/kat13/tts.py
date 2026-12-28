import sys,os,json,asyncio,ssl
import edge_tts, edge_tts.communicate as C
if hasattr(C,'_SSL_CTX'): C._SSL_CTX.load_verify_locations('/root/.ccr/ca-bundle.crt')
P=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
async def one(text,out,rate='+0%',pitch='+0Hz',voice='tr-TR-AhmetNeural'):
    await edge_tts.Communicate(text,voice,rate=rate,pitch=pitch,proxy=P).save(out)
async def main():
    for l in json.load(open(sys.argv[1])): await one(**{**l,'out':sys.argv[2]+'/'+l['out']}); print(l['out'],'ok')
asyncio.run(main())
