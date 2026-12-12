
function speakText(text){if(!('speechSynthesis' in window)){alert('Browser ini belum mendukung audio suara.');return;}speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(text);u.lang='id-ID';u.rate=.82;u.pitch=1.08;speechSynthesis.speak(u);}
let score=0, q=0;
const questions=[
{t:'Siapakah nabi pertama?',a:['Nabi Adam a.s.','Nabi Nuh a.s.','Nabi Ibrahim a.s.'],c:0},
{t:'Kitab apakah yang diturunkan kepada Nabi Daud?',a:['Taurat','Zabur','Injil'],c:1},
{t:'Siapakah nabi yang dikenal sebagai bapak para nabi?',a:['Nabi Ibrahim a.s.','Nabi Yunus a.s.','Nabi Hud a.s.'],c:0},
{t:'Apa ucapan sebelum makan?',a:['Alhamdulillah','Bismillah','Astaghfirullah'],c:1}
];
function answer(btn,correct){document.querySelectorAll('.answers button').forEach(b=>b.disabled=true);const fb=document.getElementById('feedback');if(correct){score++;document.getElementById('score').textContent=score;fb.textContent='Masya Allah, jawabanmu benar! ⭐';}else{fb.textContent='Belum tepat. Yuk, coba pelajari lagi! 🌷';}btn.style.background=correct?'#e9f9ef':'#fff0f4';}
function nextQuestion(){if(!document.getElementById('question'))return;q=(q+1)%questions.length;const item=questions[q];document.getElementById('question').textContent=item.t;document.querySelector('.answers').innerHTML=item.a.map((a,i)=>`<button onclick="answer(this,${i===item.c})">${a}</button>`).join('');document.getElementById('feedback').textContent='';}
