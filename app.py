
from flask import Flask, render_template_string
import os

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NAWAB KIING CONTROL PANEL</title>

<style>
*{box-sizing:border-box;margin:0;padding:0}
body{
    font-family:Arial,sans-serif;
    color:white;
    min-height:100vh;
    background:
      radial-gradient(circle at 10% 10%,#142b58,transparent 40%),
      linear-gradient(135deg,#050713,#10152b,#03050d);
}
.login-box{
    min-height:100vh;
    display:flex;
    align-items:center;
    justify-content:center;
    padding:20px;
}
.login-card{
    width:100%;
    max-width:400px;
    padding:30px;
    text-align:center;
    background:#080d20dd;
    border:1px solid #00eaff66;
    border-radius:20px;
    box-shadow:0 0 30px #00eaff22;
}
.logo{
    width:70px;height:70px;
    margin:0 auto 15px;
    display:flex;align-items:center;justify-content:center;
    border:2px solid #00eaff;
    border-radius:50%;
    color:#00eaff;font-size:24px;font-weight:bold;
}
h1{color:#00eaff;margin-bottom:10px}
.subtitle{color:#9aa9c3;font-size:11px;margin-bottom:25px}
input{
    width:100%;padding:14px;margin-bottom:12px;
    border:1px solid #00eaff55;border-radius:10px;
    background:#050816;color:white;
}
button{
    cursor:pointer;border:0;border-radius:10px;
    padding:13px;font-weight:bold;
}
.login-btn{
    width:100%;background:linear-gradient(135deg,#00eaff,#0875ff);
}
.error{display:none;color:#ff829b;margin-top:12px}
.container{
    display:none;max-width:1100px;margin:auto;padding:20px;
}
.navbar{
    display:flex;justify-content:space-between;align-items:center;
    padding:15px;background:#050816cc;border-radius:12px;
    border:1px solid #ffffff18;
}
.brand{font-weight:bold;letter-spacing:1px}
.online{color:#00ff9d;font-size:12px}
.hero{text-align:center;padding:40px 10px}
.hero h1{font-size:clamp(25px,6vw,45px)}
.hero p{margin-top:10px;color:#aab6ca;font-size:12px}
.stats{
    display:grid;grid-template-columns:repeat(3,1fr);
    gap:10px;margin-bottom:20px;
}
.stat{
    text-align:center;padding:15px;
    background:#050816bb;border:1px solid #ffffff15;
    border-radius:12px;
}
.stat-value{color:#00eaff;font-weight:bold}
.stat-label{color:#8996a9;font-size:10px;margin-top:5px}
.services{
    display:grid;grid-template-columns:repeat(2,1fr);gap:15px;
}
.box{
    padding:25px 20px;text-align:center;
    background:#050816cc;border:1px solid #ffffff18;
    border-radius:16px;
}
.card-icon{
    width:55px;height:55px;margin:0 auto 15px;
    display:flex;align-items:center;justify-content:center;
    border-radius:15px;background:#00eaff12;
    border:1px solid #00eaff44;color:#00eaff;font-weight:bold;
}
.box h2{font-size:16px;margin-bottom:10px}
.box p{color:#aab6ca;font-size:12px;line-height:1.6;margin-bottom:18px}
.btn{
    display:block;width:100%;padding:13px;
    border-radius:10px;text-decoration:none;
    color:white;font-size:12px;font-weight:bold;
}
.cyan{background:linear-gradient(135deg,#00eaff,#0875ff);color:#001018}
.purple{background:linear-gradient(135deg,#ff25dc,#8e19ff)}
.blue{background:linear-gradient(135deg,#1877f2,#0758c9)}
.green{background:linear-gradient(135deg,#25d366,#128c4b)}
.telegram{background:linear-gradient(135deg,#0088cc,#006ca5)}
.instagram{background:linear-gradient(135deg,#f09433,#dc2743,#bc1888)}
.footer{text-align:center;padding:25px;color:#9ca8b9;font-size:11px}
.footer span{color:#00eaff}
@media(max-width:650px){
    .services{grid-template-columns:1fr}
    .container{padding:10px}
    .hero{padding:30px 5px}
}
</style>
</head>
<body>

<!-- LOGIN SCREEN -->
<div class="login-box" id="loginBox">
  <div class="login-card">
    <div class="logo">NK</div>
    <h1>NAWAB KIING</h1>
    <div class="subtitle">SECURE CONTROL PANEL</div>

    <input id="username" placeholder="Username">
    <input id="password" type="password" placeholder="Password">

    <button class="login-btn" onclick="login()">LOGIN TO PANEL</button>
    <div class="error" id="loginError">Wrong username or password</div>
  </div>
</div>

<!-- MAIN DASHBOARD -->
<div class="container" id="mainContent">

<nav class="navbar">
  <div class="brand">NAWAB KIING SYSTEM</div>
  <div class="online">● ONLINE</div>
</nav>

<header class="hero">
  <h1>NAWAB KIING</h1>
  <p>ADVANCED CONTROL PANEL</p>
</header>

<section class="stats">
  <div class="stat">
    <div class="stat-value">READY</div>
    <div class="stat-label">SYSTEM</div>
  </div>
  <div class="stat">
    <div class="stat-value">24/7</div>
    <div class="stat-label">SERVICE</div>
  </div>
  <div class="stat">
    <div class="stat-value">LIVE</div>
    <div class="stat-label">STATUS</div>
  </div>
</section>

<section class="services">

  <!-- FB DC SERVER 1 -->
  <div class="box">
    <div class="card-icon">FB</div>
    <h2>FB CONVO SERVER 1</h2>
    <p>Open your first deployed server.</p>

    <!-- https://g5weghrgyu.apps.bot-hosting.cloud/-->
    <a class="btn purple"
       href="https://09y1gl4crt.apps.bot-hosting.cloud"
       target="_blank" rel="noopener noreferrer">
       OPEN SERVER 1
    </a>
  </div>

  <!-- FB DC SERVER 2 -->
  <div class="box">
    <div class="card-icon">FB</div>
    <h2>FB CONVO SERVER 2</h2>
    <p>Open your second deployed server.</p>

    <!-- https://09y1gl4crt.apps.bot-hosting.cloud/ -->
    <a class="btn purple"
       href="https://g5weghrgyu.apps.bot-hosting.cloud/"
       target="_blank" rel="noopener noreferrer">
       OPEN SERVER 2
    </a>
  </div>

  <!-- FB CONVO SERVER 3-->
  <div class="box">
    <div class="card-icon">POST</div>
    <h2>FB CONVO SERVER3</h2>
    <p>Open your deployed post dashboard.</p>

    <!-- https://jbmd0r7pho.apps.bot-hosting.cloud/ -->
    <a class="btn cyan"
       href="http://127.0.0.1:5005"
       target="_blank" rel="noopener noreferrer">
       OPEN FB POST SERVER
    </a>
  </div>

  <!-- FB CONVO SERVER4 -->
  <div class="box">
    <div class="card-icon">MSG</div>
    <h2>FB CONVO SERVER4</h2>
    <p>Open your deployed conversation server.</p>

    <!-- https://hvow6qd3z8.apps.bot-hosting.cloud/ -->
    <a class="btn purple"
       href="http://127.0.0.1:5004/"
       target="_blank" rel="noopener noreferrer">
       OPEN FB CONVO SERVER
    </a>
  </div>

  <!-- FB TOKEN CHECKR-->
  <div class="box">
    <div class="card-icon">tk</div>
    <h2>FACEBOOK</h2>
    <p>Open token checkr</p>

    <!-- https://token-checker77.onrender.com/-->
    <a class="btn Facebook"
       href="https://www.facebook.com/"
       target="_blank" rel="noopener noreferrer">
       OPEN TOKEN CHECKR 
    </a>
  </div>

  <!-- GROUP UID FINDER-->
  <div class="box">
    <div class="card-icon">uid</div>
    <h2>FACEBOOK</h2>
    <p>Open uid finder.</p>

    <!-- https://group-uid.vercel.app/-->
    <a class="btn green"
       href="https://wa.me/"
       target="_blank" rel="noopener noreferrer">
       OPEN UID FINDER 
    </a>
  </div>

  <!-- TELEGRAM LINK -->
  <div class="box">
    <div class="card-icon">TG</div>
    <h2>TELEGRAM</h2>
    <p>Open Telegram.</p>

    <!-- -->
    <a class="btn telegram"
       href="https://t.me/"
       target="_blank" rel="noopener noreferrer">
       OPEN TELEGRAM
    </a>
  </div>

  <!-- UPCOMING -->
  <div class="box">
    <div class="card-icon">★</div>
    <h2>UPCOMING</h2>
    <p>More services coming soon.</p>
    <a class="btn instagram"
       href="https://www.instagram.com/"
       target="_blank" rel="noopener noreferrer">
       VISIT
    </a>
  </div>

</section>

<footer class="footer">
  © 2026 <span>NAWAB KIING</span> • CONTROL PANEL
</footer>
</div>

<script>
function login(){
  const user=document.getElementById("username").value.trim();
  const pass=document.getElementById("password").value;
  const error=document.getElementById("loginError");

  if(user==="admin" && pass==="1234"){
    document.getElementById("loginBox").style.display="none";
    document.getElementById("mainContent").style.display="block";
    document.body.style.overflow="auto";
  }else{
    error.style.display="block";
  }
}

document.getElementById("password").addEventListener("keydown",function(e){
  if(e.key==="Enter") login();
});

document.getElementById("username").addEventListener("keydown",function(e){
  if(e.key==="Enter") document.getElementById("password").focus();
});
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
