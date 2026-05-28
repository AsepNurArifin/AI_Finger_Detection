from gtts import gTTS


numbers = {

    0: "nol",
    1: "satu",
    2: "dua",
    3: "tiga",
    4: "empat",
    5: "lima",
    6: "enam",
    7: "tujuh",
    8: "delapan",
    9: "sembilan",
    10: "sepuluh"
}


for number, text in numbers.items():

    tts = gTTS(
        text=text,
        lang='id'
    )

    tts.save(f"audio/{number}.mp3")

    print(f"saved {number}.mp3")