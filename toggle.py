from kasa import SmartPlug
import asyncio

async def toggle_plug():
    plug = SmartPlug("192.168.1.136")    # local IP of your plug
    await plug.update()
    print("Current state:", plug.is_on)

    if plug.is_on:
        await plug.turn_off()
    else:
        await plug.turn_on()

asyncio.run(toggle_plug())
