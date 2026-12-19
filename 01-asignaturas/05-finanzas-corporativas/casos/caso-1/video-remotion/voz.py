import asyncio, json, os, sys
import edge_tts
from mutagen.mp3 import MP3
VOZ = sys.argv[1] if len(sys.argv) > 1 else "es-CO-GonzaloNeural"
guion = json.load(open("src/guion.json", encoding="utf-8"))
os.makedirs("public/audio", exist_ok=True)
async def uno(texto, ruta):
    if os.path.exists(ruta) and os.path.getsize(ruta) > 1000:
        return
    for intento in range(4):
        try:
            await edge_tts.Communicate(texto, VOZ, rate="+22%").save(ruta)
            return
        except Exception as e:
            print("reintento", ruta, e); await asyncio.sleep(2)
    raise RuntimeError(ruta)
async def main():
    sem = asyncio.Semaphore(6)
    tareas = []
    for i, esc in enumerate(guion):
        for j, t in enumerate(esc["beats"]):
            ruta = f"public/audio/s{i:02d}_b{j:02d}.mp3"
            async def run(t=t, ruta=ruta):
                async with sem: await uno(t, ruta)
            tareas.append(run())
    await asyncio.gather(*tareas)
    timing = []
    for i, esc in enumerate(guion):
        timing.append([round(MP3(f"public/audio/s{i:02d}_b{j:02d}.mp3").info.length, 3) for j in range(len(esc["beats"]))])
    json.dump(timing, open("src/timing.json", "w"), indent=0)
    total = sum(sum(t) for t in timing)
    print("beats", sum(len(t) for t in timing), "segundos", round(total), "min", round(total/60, 1))
asyncio.run(main())
