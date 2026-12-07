import asyncio,sys
from playwright.async_api import async_playwright
base=sys.argv[1]; tag=sys.argv[2]; pages=sys.argv[3].split(','); full=len(sys.argv)>4
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for w,h in [(1440,900),(390,844)]:
            c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
            await c.add_init_script("sessionStorage.setItem('h1_intro','1')")
            pg=await c.new_page(); errs=[]
            pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
            pg.on('pageerror',lambda e: errs.append(str(e)))
            for path in pages:
                await pg.goto(base+path,wait_until='load'); await pg.wait_for_timeout(1500)
                n=path.replace('/','_').replace('.html','') or 'index'
                await pg.screenshot(path=f'/workspace/fb61556665470324-work/shots/{tag}_{n}_{w}_hero.png')
                if full:
                    y=0
                    while y < await pg.evaluate('document.body.scrollHeight'):
                        y+=600; await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(120)
                    await pg.wait_for_timeout(1500); await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(300)
                    await pg.screenshot(path=f'/workspace/fb61556665470324-work/shots/{tag}_{n}_{w}_full.png',full_page=True)
                sw=await pg.evaluate('document.documentElement.scrollWidth')
                print(path,w,'sw',sw,'errs',errs); errs.clear()
            await c.close()
        await b.close()
asyncio.run(main())
