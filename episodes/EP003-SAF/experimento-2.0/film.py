"""uso: film.py ini fim fps saida.mp4  (quadros [ini,fim) de uma linha do tempo a FPS)"""
import sys,asyncio,subprocess,os
from playwright.async_api import async_playwright
a,b,fps,out=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await br.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('ERR',str(e)[:400],flush=True))
        await pg.goto('http://localhost:8123/index.html');await pg.wait_for_function('window.READY',timeout=120000)
        tmp=out.replace('.mp4','.tmp.mp4')
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-r',str(fps),tmp],stdin=subprocess.PIPE)
        for i in range(a,b):
            await pg.evaluate('x=>seek(x)',i/fps);ff.stdin.write(await pg.screenshot(type='jpeg',quality=93))
            if i%60==0: print(i,flush=True)
        ff.stdin.close();rc=ff.wait();await br.close()
        if rc==0: os.replace(tmp,out);print('OK',out,flush=True)
asyncio.run(main())
