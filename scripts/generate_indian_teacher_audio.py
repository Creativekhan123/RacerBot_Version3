"""Generate calm, natural Indian English classroom narration MP3s (en-IN-PrabhatNeural)
and update audio/narration_manifest.js and audio/manifest.json for Version 3."""

import asyncio
import json
import os
import edge_tts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO_DIR = os.path.join(ROOT, "audio")
VOICE = "en-IN-PrabhatNeural"
RATE = "-6%"

# Exact 31 Version 3 beats matching Chapters 0-7 in racer_video_guide.js
SCRIPT_BEATS = [
    # CH 0: Meet the Fork Robot
    (0, "Hello students, welcome to today's robotics session! Let us meet the Autonomous Racer Robot, also called the 4WD Fork Robot. No remote control and no camera — it thinks and steers completely on its own using Arduino logic."),
    (1, "Notice the three HC-SR04 ultrasonic sensors mounted inside its angled blue front bumper. They continuously send out 40 kilohertz sound waves to detect obstacles ahead and steer smoothly around them."),
    (2, "In the next few minutes, we will walk calmly through all thirteen components, complete under-chassis and top-deck assembly, pin-by-pin wiring, the Arduino program, and a live obstacle course run."),

    # CH 1: All 13 Required Components
    (1, "Let us inspect all thirteen parts step by step. First is the brain of our robot: an Arduino Uno microcontroller running at 16 megahertz with 14 digital pins to read sensors and command our motors."),
    (1, "Second are three HC-SR04 ultrasonic sensors arranged left, center, and right. Together they give the robot clear forward and side distance readings from 2 centimeters all the way to 400 centimeters."),
    (1, "Third through sixth handle power and movement: an L298N dual H-bridge motor driver, four strong-magnet BO DC gear motors, and two DMEGC 18650 lithium-ion cells inside a protective switched battery box."),
    (1, "Seventh through ninth form our mechanical structure: a laser-cut 125 by 180 millimeter MDF chassis plate, four galvanized steel L-bracket clamps underneath, and our cobalt-blue 3D-printed front ultrasonic holder."),
    (1, "Finally, parts ten through thirteen complete the hardware kit: four high-grip 65 millimeter yellow BO wheels with rubber tires, M3 mounting screws, heavy-duty double-sided tape, and multi-color DuPont jumper wires."),

    # CH 2: Step-by-Step 3D Mechanical Assembly
    (2, "Now let us begin the mechanical build cleanly step by step. First, bolt all four yellow BO gear motors underneath the corners of the MDF chassis using the galvanized steel L-clamps and M3 screws so every axle sits level."),
    (2, "Step two: align the rectangular hub slot and press-fit all four 65 millimeter yellow BO wheels firmly onto the white motor shafts. Notice how their treaded black rubber tires provide steady ground clearance."),
    (2, "Step three: mount the enclosed 18650 battery holder at the rear using double-sided tape, place the L298N driver mid-rear with its heatsink facing back, and secure the Arduino Uno at the front-center with M3 screws."),
    (2, "Step four: bolt the cobalt-blue 3D-printed front bracket onto the front edge of the MDF deck, and gently slide all three HC-SR04 ultrasonic sensors from behind so their twin metal transducers fit snugly through the front holes."),

    # CH 3: Ultrasonic Sensor Wiring (D2-D7)
    (3, "Now let us carefully wire the sensors. Start by connecting the Arduino 5 volt pin to VCC on all three ultrasonic sensors, and Arduino GND to every sensor GND pin as a shared power rail."),
    (3, "Next, wire the left ultrasonic sensor: connect its trigger pin to Arduino digital pin D2, and its echo pin to digital pin D3."),
    (3, "For the center forward sensor, connect trigger to Arduino pin D4, and echo to Arduino pin D5."),
    (3, "Finally, wire the right ultrasonic sensor with trigger to D6 and echo to D7. Remember our physics formula: distance in centimeters equals echo pulse time multiplied by 0.0343 divided by two."),

    # CH 4: L298N Driver & 4WD Parallel Motors
    (4, "Now let us connect the L298N motor driver signals. Facing the front of the L298N, wire IN1 to D9, IN2 to D8 for the left motors, and wire IN3 to D11 and IN4 to D12 for the right motors."),
    (4, "Here is an important classroom tip: keep both yellow 5 volt jumper caps firmly fitted on the ENA and ENB enable pins so both H-bridge motor channels stay active at all times."),
    (4, "For true four-wheel drive, wire both left BO motors in parallel to screw terminals OUT1 and OUT2, and both right BO motors in parallel to OUT3 and OUT4 so each pair rotates together in sync."),

    # CH 5: 18650 Li-Ion + Switch & Safety Rules
    (5, "Now let us wire battery power safely. Keep the 18650 battery holder switch in the OFF position first. Connect the red positive wire to L298N 12 volt input, and the black negative wire to L298N GND."),
    (5, "Do not miss this crucial step: run a jumper wire between L298N GND and Arduino GND. Without this common ground connection, both boards cannot share a reference voltage and the motors will behave unpredictably."),
    (5, "Finally, wire the L298N regulated 5 volt output to the Arduino VIN pin. Never plug the 7.4 volt battery directly into the Arduino 5 volt or digital pins, or the microcontroller can get damaged."),

    # CH 6: Arduino Code Walkthrough
    (6, "Let us inspect our Arduino sketch autoracerl298n.ino. Using zero external libraries, it defines pins D2 through D12, sets a 15 centimeter front obstacle threshold, a 17 centimeter side threshold, and scans every 50 milliseconds."),
    (6, "The getDistance helper function fires a 10 microsecond trigger pulse, measures how long the echo pin stays HIGH using pulseIn, and converts that round-trip time cleanly into centimeters."),
    (6, "Our motorControl function takes left and right PWM speeds from zero to 255. Passing 255 to both drives forward at full speed, while setting one side to zero pivots the robot cleanly in place."),
    (6, "Inside the main decision loop, whenever the center sensor reads below 15 centimeters, the Arduino compares left versus right distance and immediately steers toward the wider open path."),

    # CH 7: Live Autonomous Obstacle Run
    (7, "Once the code is uploaded, place the robot on the floor and slide the rear 18650 battery holder switch to ON. Since the path ahead is clear, all four BO wheels roll forward smoothly at PWM 255."),
    (7, "Now a barrier appears on the left within 17 centimeters. The left ultrasonic alert triggers and Arduino runs motorControl 200 comma 0, pivoting cleanly to the right."),
    (7, "Next, the right sensor spots an obstacle under 17 centimeters. The Arduino pivots the robot cleanly to the left with motorControl 0 comma 255."),
    (7, "Now a wall blocks the front path below 15 centimeters while the right corner is also closed. Comparing sensors, Arduino sees wider open space on the left and turns straight into the clear lane."),
    (7, "And across the finish arch! You have now seen every component, mechanical fit, wire connection, and code block of Version 3. Scroll down to download the STL, DXF, and Arduino sketch to build your own."),
]


def mp3_duration_seconds(path: str) -> float:
    data = open(path, "rb").read()
    bitrates_v1 = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0]
    bitrates_v2 = [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160, 0]
    sr_v1 = [44100, 48000, 32000, 0]
    sr_v2 = [22050, 24000, 16000, 0]
    sr_v25 = [11025, 12000, 8000, 0]

    i, n, dur = 0, len(data), 0.0
    if data[:3] == b"ID3" and len(data) >= 10:
        sz = ((data[6] & 0x7F) << 21) | ((data[7] & 0x7F) << 14) | ((data[8] & 0x7F) << 7) | (data[9] & 0x7F)
        i = 10 + sz

    while i + 4 <= n:
        if data[i] == 0xFF and (data[i + 1] & 0xE0) == 0xE0:
            ver = (data[i + 1] >> 3) & 3
            layer = (data[i + 1] >> 1) & 3
            br_idx = (data[i + 2] >> 4) & 0xF
            sr_idx = (data[i + 2] >> 2) & 3
            pad = (data[i + 2] >> 1) & 1
            if ver != 1 and layer == 1 and br_idx not in (0, 15) and sr_idx != 3:
                br = (bitrates_v1[br_idx] if ver == 3 else bitrates_v2[br_idx]) * 1000
                sr = sr_v1[sr_idx] if ver == 3 else (sr_v2[sr_idx] if ver == 2 else sr_v25[sr_idx])
                spf = 1152 if ver == 3 else 576
                flen = int((spf / 8) * br / sr) + pad
                if flen > 0:
                    dur += spf / sr
                    i += flen
                    continue
        i += 1
    return round(dur, 2)


async def generate_one(idx: int, text: str, sem: asyncio.Semaphore):
    out_path = os.path.join(AUDIO_DIR, f"beat_{idx:02d}.mp3")
    async with sem:
        comm = edge_tts.Communicate(text, VOICE, rate=RATE)
        await comm.save(out_path)
    sz = os.path.getsize(out_path)
    dur = mp3_duration_seconds(out_path)
    assert sz > 4096 and dur > 1.0, f"Invalid audio for beat_{idx:02d}: size={sz}, dur={dur}"
    print(f"beat_{idx:02d}.mp3: {sz:6d} B | {dur:5.2f}s")
    return sz, dur


async def main():
    os.makedirs(AUDIO_DIR, exist_ok=True)
    sem = asyncio.Semaphore(4)
    tasks = [generate_one(i, txt, sem) for i, (_ch, txt) in enumerate(SCRIPT_BEATS)]
    results = await asyncio.gather(*tasks)

    beats_manifest = []
    total_sec = 0.0
    for i, ((ch, _txt), (_sz, dur)) in enumerate(zip(SCRIPT_BEATS, results)):
        total_sec += dur
        beats_manifest.append({
            "id": f"beat_{i:02d}",
            "ch": ch,
            "src": f"audio/beat_{i:02d}.mp3?v=3",
            "duration": dur,
        })

    manifest = {
        "voiceId": VOICE,
        "modelId": "edge-tts-neural-in",
        "totalAudioSec": round(total_sec, 2),
        "beats": beats_manifest,
    }

    with open(os.path.join(AUDIO_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    js_content = (
        "/* Auto-generated by scripts/generate_indian_teacher_audio.py (Indian English Classroom Voice) */\n"
        + "window.RACER_NARRATION_MANIFEST = "
        + json.dumps(manifest, indent=2)
        + ";\n"
    )
    with open(os.path.join(AUDIO_DIR, "narration_manifest.js"), "w", encoding="utf-8") as f:
        f.write(js_content)

    print(f"DONE: 31 Indian English beats generated, totalAudioSec={manifest['totalAudioSec']}s")


if __name__ == "__main__":
    asyncio.run(main())
