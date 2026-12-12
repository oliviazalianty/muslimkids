from flask import Flask, render_template, request, redirect, url_for, session
from markupsafe import escape
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "ganti-secret-key-sebelum-publikasi")

PROPHETS = [
("Adam","Manusia pertama dan nabi pertama. Allah menciptakannya dan mengajarkan nama-nama kepadanya. Adam dan Hawa tinggal di surga, lalu menjalani kehidupan di bumi setelah melakukan kekeliruan dan memohon ampun kepada Allah.","Belajar bahwa manusia bisa keliru, tetapi harus segera bertobat dan menaati Allah."),
("Idris","Nabi Idris dikenal sebagai hamba yang sangat membenarkan ajaran Allah dan memiliki kedudukan yang tinggi. Al-Qur’an menyebutnya sebagai orang yang sabar dan benar.","Rajin belajar, berkata benar, dan bersabar."),
("Nuh","Nabi Nuh mengajak kaumnya menyembah Allah selama waktu yang sangat panjang. Banyak orang menolak ajakannya. Allah memerintahkannya membuat kapal, lalu orang-orang beriman diselamatkan dari banjir besar.","Tetap sabar melakukan kebaikan meskipun tidak mudah."),
("Hud","Nabi Hud diutus kepada kaum ‘Ad yang kuat dan memiliki bangunan megah. Ia mengingatkan mereka agar tidak sombong dan hanya menyembah Allah. Kaumnya yang menolak mendapat azab berupa angin yang sangat dahsyat.","Jangan sombong karena kekuatan atau kekayaan."),
("Saleh","Nabi Saleh diutus kepada kaum Tsamud. Ia mengajak mereka bertauhid dan Allah memberikan unta betina sebagai tanda kekuasaan-Nya. Kaumnya melanggar perintah Allah dan menolak peringatan.","Hormati tanda-tanda kebesaran Allah dan jangan melanggar janji."),
("Ibrahim","Nabi Ibrahim mengajak ayah dan kaumnya meninggalkan penyembahan berhala. Ia berdialog dengan penuh keberanian dan keyakinan. Allah menyelamatkannya ketika kaumnya berusaha mencelakakannya. Ibrahim kemudian menjadi teladan tauhid.","Berani membela kebenaran dengan cara yang bijaksana."),
("Luth","Nabi Luth mengingatkan kaumnya agar meninggalkan perbuatan buruk dan kembali taat kepada Allah. Sebagian besar kaumnya menolak nasihatnya. Allah menyelamatkan Luth dan keluarganya yang beriman.","Jaga perilaku dan dengarkan nasihat yang baik."),
("Ismail","Nabi Ismail adalah putra Nabi Ibrahim. Ia dikenal sebagai anak yang sabar dan menepati janji. Bersama ayahnya, ia membantu membangun Ka’bah atas perintah Allah.","Taat kepada Allah, sabar, dan menghormati orang tua."),
("Ishaq","Nabi Ishaq adalah putra Nabi Ibrahim dan ayah Nabi Ya’qub. Kelahirannya menjadi kabar gembira bagi Ibrahim dan keluarganya. Allah menjadikannya nabi yang saleh.","Syukuri nikmat dan teruskan kebaikan keluarga."),
("Ya’qub","Nabi Ya’qub adalah ayah Nabi Yusuf. Ia menghadapi ujian keluarga dengan kesabaran dan tetap berharap kepada rahmat Allah.","Bersabar dan tidak berputus asa dari rahmat Allah."),
("Yusuf","Nabi Yusuf mengalami berbagai ujian sejak kecil. Ia berpisah dari keluarganya, menghadapi fitnah, dan pernah dipenjara. Dengan pertolongan Allah, ia kemudian memperoleh kedudukan penting dan memaafkan saudara-saudaranya.","Jaga kehormatan, bersabar, dan memaafkan."),
("Ayyub","Nabi Ayyub mendapat ujian berat dalam kehidupan, tetapi tetap berdoa dan bersabar. Allah kemudian mengangkat kesulitannya dan memberikan rahmat kepadanya.","Sabar ketika diuji dan tetap berdoa."),
("Syu’aib","Nabi Syu’aib mengajak penduduk Madyan menyembah Allah serta berlaku jujur dalam perdagangan. Ia melarang mereka mengurangi takaran dan timbangan.","Jujur saat berdagang dan dalam semua kegiatan."),
("Musa","Nabi Musa diutus menghadapi Fir’aun yang berlaku zalim. Allah memberinya berbagai tanda mukjizat dan menolong Bani Israil keluar dari penindasan. Musa juga menerima wahyu dan petunjuk dari Allah.","Percaya kepada pertolongan Allah dan berani menegakkan kebenaran."),
("Harun","Nabi Harun adalah saudara Nabi Musa yang membantu menyampaikan dakwah kepada Fir’aun dan Bani Israil. Ia dikenal fasih berbicara dan mendampingi Musa dalam tugas kenabian.","Saling membantu dalam kebaikan."),
("Dzulkifli","Al-Qur’an menyebut Dzulkifli sebagai orang yang sabar dan termasuk hamba pilihan. Keterangan rinci tentang perjalanan hidupnya tidak dijelaskan panjang dalam Al-Qur’an.","Menepati tanggung jawab dan bersabar."),
("Daud","Nabi Daud diberi kitab Zabur dan kemampuan memutuskan perkara dengan adil. Ia juga dikenal sebagai pemimpin yang banyak beribadah dan bersyukur kepada Allah.","Bersikap adil dan rajin bersyukur."),
("Sulaiman","Nabi Sulaiman diberi kerajaan dan kemampuan istimewa oleh Allah, termasuk memahami komunikasi hewan. Ia menggunakan kekuasaannya untuk menegakkan kebaikan dan bersyukur.","Gunakan kepandaian dan kekuasaan untuk kebaikan."),
("Ilyas","Nabi Ilyas mengajak kaumnya meninggalkan penyembahan berhala dan kembali menyembah Allah. Ia tetap menyampaikan kebenaran meskipun menghadapi penolakan.","Teguh dalam keimanan."),
("Ilyasa","Nabi Ilyasa termasuk hamba pilihan dan orang-orang terbaik menurut Al-Qur’an. Rincian kisah hidupnya tidak diterangkan secara panjang.","Teruskan perjuangan dalam kebaikan."),
("Yunus","Nabi Yunus menghadapi penolakan kaumnya. Dalam perjalanan dakwahnya terjadi peristiwa ketika ia berada dalam perut ikan. Ia berdoa dan bertasbih, lalu Allah menyelamatkannya.","Jangan berputus asa dan selalu kembali kepada Allah."),
("Zakaria","Nabi Zakaria berdoa kepada Allah memohon keturunan yang saleh. Allah mengabulkan doanya dengan kelahiran Yahya meskipun Zakaria telah lanjut usia.","Terus berdoa dan berharap kepada Allah."),
("Yahya","Nabi Yahya diberi hikmah sejak kecil. Ia dikenal saleh, lembut, menjaga diri, dan berbakti kepada orang tuanya.","Berakhlak baik sejak kecil dan hormati orang tua."),
("Isa","Nabi Isa lahir dari Maryam tanpa ayah atas kehendak Allah. Allah memberinya Injil dan mukjizat dengan izin-Nya. Isa mengajak Bani Israil menyembah Allah.","Yakin pada kekuasaan Allah dan berbuat baik."),
("Muhammad","Nabi Muhammad adalah nabi dan rasul terakhir. Beliau menerima Al-Qur’an, mengajarkan tauhid, kasih sayang, kejujuran, dan akhlak mulia. Perjuangan dakwahnya menjadi teladan bagi umat Islam.","Meneladani kejujuran, kasih sayang, kesabaran, dan akhlak Rasulullah.")
]

DUAS = [
("Sebelum makan","بِسْمِ اللَّهِ","Bismillah","Dengan nama Allah."),
("Sesudah makan","الْحَمْدُ لِلَّهِ","Alhamdulillah","Segala puji bagi Allah."),
("Sebelum tidur","بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا","Bismika Allahumma amuutu wa ahyaa","Dengan nama-Mu ya Allah, aku mati dan aku hidup."),
("Bangun tidur","الْحَمْدُ لِلَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا أَمَاتَنَا وَإِلَيْهِ النُّشُورُ","Alhamdulillaahil-ladzii ahyaanaa ba’da maa amaatanaa wa ilaihin-nusyuur","Segala puji bagi Allah yang menghidupkan kami setelah mematikan kami, dan kepada-Nya kami dibangkitkan."),
("Masuk kamar mandi","اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْخُبُثِ وَالْخَبَائِثِ","Allahumma inni a’uudzu bika minal-khubutsi wal-khabaa’its","Ya Allah, aku berlindung kepada-Mu dari gangguan setan laki-laki dan perempuan."),
("Keluar kamar mandi","غُفْرَانَكَ","Ghufraanaka","Aku memohon ampunan-Mu."),
("Memohon ilmu","رَبِّ زِدْنِي عِلْمًا","Rabbi zidnii ‘ilmaa","Ya Tuhanku, tambahkanlah ilmu kepadaku."),
("Untuk orang tua","رَبِّ اغْفِرْ لِي وَلِوَالِدَيَّ وَارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا","Rabbighfir lii wa liwaalidayya warhamhumaa kamaa rabbayaanii shaghiiraa","Ya Tuhanku, ampunilah aku dan kedua orang tuaku, serta sayangilah mereka sebagaimana mereka menyayangiku ketika kecil.")
]

@app.route("/", methods=["GET","POST"])
def login():
    if request.method == "POST":
        name = request.form.get("name","").strip()[:30]
        if name:
            session["child_name"] = name
            return redirect(url_for("home"))
    return render_template("login.html")

@app.route("/keluar")
def logout():
    session.clear()
    return redirect(url_for("login"))

def child_required():
    return "child_name" in session

@app.route("/beranda")
def home():
    if not child_required(): return redirect(url_for("login"))
    return render_template("home.html", name=session["child_name"])

@app.route("/nabi")
def prophets():
    if not child_required(): return redirect(url_for("login"))
    return render_template("prophets.html", prophets=PROPHETS)

@app.route("/doa")
def duas():
    if not child_required(): return redirect(url_for("login"))
    return render_template("duas.html", duas=DUAS)

@app.route("/kisah/<int:index>")
def story(index):
    if not child_required(): return redirect(url_for("login"))
    if index < 0 or index >= len(PROPHETS): return redirect(url_for("prophets"))
    return render_template("story.html", prophet=PROPHETS[index], index=index, total=len(PROPHETS))

@app.route("/kuis")
def quiz():
    if not child_required(): return redirect(url_for("login"))
    return render_template("quiz.html")

if __name__ == "__main__":
    app.run(debug=True)
