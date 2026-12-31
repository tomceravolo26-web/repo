import skia,time,numpy as np
s=skia.Surface(1080,1920); im=skia.Image.fromarray(np.random.randint(0,255,(2100,3200,4),np.uint8))
t=time.time()
for i in range(20):
    with s as c:
        c.clear(0); c.save(); c.scale(1.1+i*.001,1.1); c.drawImage(im,-500,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); c.restore()
        p=skia.Paint(Color=0xffffffff,AntiAlias=True); c.drawString('TESTE',100,900,skia.Font(None,200),p)
    a=s.toarray()
print((time.time()-t)/20)
