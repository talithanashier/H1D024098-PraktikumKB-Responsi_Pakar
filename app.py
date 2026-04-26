from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/konsultasi")
def konsultasi():
    return render_template("konsultasi.html")

@app.route("/hasil", methods=["POST"])
def hasil():
    tujuan = request.form.get("tujuan")
    makan = request.form.get("makan")
    aktivitas = request.form.get("aktivitas")
    lelah = request.form.get("lelah")
    junk = request.form.get("junk")
    sarapan = request.form.get("sarapan")
    air = request.form.get("air")
    tidur = request.form.get("tidur")
    ngemil = request.form.get("ngemil")
    olahraga = request.form.get("olahraga")
    makanan = request.form.get("makanan")
    energi = request.form.get("energi")

    rekomendasi = []
    saran = []
    kebiasaan = []

    if tujuan == "naik":
        rekomendasi.append("Fokus pada peningkatan berat badan secara sehat.")
        saran.append("Tambahkan kalori dari makanan bergizi seperti telur, ayam, tahu, tempe, susu, dan kacang-kacangan.")
    elif tujuan == "turun":
        rekomendasi.append("Fokus pada penurunan berat badan secara bertahap.")
        saran.append("Kurangi makanan tinggi gula dan lemak, lalu perbanyak aktivitas fisik ringan.")
    else:
        rekomendasi.append("Fokus menjaga berat badan agar tetap stabil.")
        saran.append("Pertahankan pola makan seimbang dan aktivitas fisik rutin.")

    if makan == "tidak":
        kebiasaan.append("Buat jadwal makan lebih teratur, minimal 3 kali sehari.")

    if aktivitas == "rendah":
        kebiasaan.append("Mulai aktivitas ringan seperti jalan kaki 15–30 menit per hari.")
    elif aktivitas == "tinggi":
        saran.append("Pastikan kebutuhan energi dan cairan cukup karena aktivitas kamu tinggi.")

    if lelah == "ya":
        kebiasaan.append("Perhatikan kualitas tidur, asupan air, dan makanan bergizi agar tubuh tidak mudah lelah.")

    if junk == "ya":
        kebiasaan.append("Kurangi junk food dan ganti dengan makanan rumahan yang lebih bergizi.")

    if sarapan == "ya":
        kebiasaan.append("Jangan sering melewatkan sarapan karena tubuh butuh energi di awal hari.")

    if air == "kurang":
        kebiasaan.append("Tingkatkan konsumsi air putih agar metabolisme dan konsentrasi lebih baik.")

    if tidur == "kurang":
        kebiasaan.append("Usahakan tidur cukup karena kurang tidur dapat mengganggu energi dan pola makan.")
    elif tidur == "lebih":
        kebiasaan.append("Seimbangkan tidur yang cukup dengan aktivitas ringan agar tubuh tetap aktif.")

    if ngemil == "ya":
        kebiasaan.append("Batasi ngemil malam, terutama makanan manis atau berminyak.")

    if olahraga == "tidak":
        kebiasaan.append("Mulai olahraga ringan 2–3 kali seminggu agar tubuh lebih bugar.")

    if makanan == "karbo":
        saran.append("Seimbangkan karbohidrat dengan protein, sayur, dan buah.")
    elif makanan == "lemak":
        saran.append("Kurangi gorengan dan makanan berlemak berlebihan.")
    elif makanan == "protein":
        saran.append("Asupan protein sudah baik, tetap imbangi dengan karbohidrat kompleks dan sayur.")
    else:
        saran.append("Pola makan seimbang sudah baik, pertahankan konsistensinya.")

    if energi == "mudah_turun":
        kebiasaan.append("Pilih makanan yang memberi energi stabil seperti nasi, oatmeal, telur, buah, dan air putih.")
    elif energi == "lemas":
        kebiasaan.append("Sering lemas bisa terjadi karena kurang makan, kurang tidur, atau kurang cairan.")

    if not kebiasaan:
        kebiasaan.append("Kebiasaan harian kamu sudah cukup baik. Pertahankan secara konsisten.")

    return render_template(
        "hasil.html",
        rekomendasi=rekomendasi,
        saran=saran,
        kebiasaan=kebiasaan
    )

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=8001)