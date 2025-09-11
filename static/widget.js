(function(){
  const ORIGIN = window.location.origin;
  const BOT_SLUG = "demo"; // replace with your bot slug
  let sid = localStorage.getItem("bot_sid");
  if(!sid){ sid = Math.random().toString(36).slice(2); localStorage.setItem("bot_sid", sid); }

  const btn = document.createElement("button");
  btn.textContent = "Chat with us";
  btn.style.position="fixed"; btn.style.right="20px"; btn.style.bottom="20px";
  btn.style.padding="12px 16px"; btn.style.borderRadius="999px"; btn.style.boxShadow="0 4px 20px rgba(0,0,0,.15)";
  document.body.appendChild(btn);

  const panel = document.createElement("div");
  panel.style.position="fixed"; panel.style.right="20px"; panel.style.bottom="70px";
  panel.style.width="320px"; panel.style.maxHeight="60vh"; panel.style.overflow="auto";
  panel.style.background="#fff"; panel.style.border="1px solid #eee"; panel.style.borderRadius="12px";
  panel.style.boxShadow="0 8px 40px rgba(0,0,0,.15)"; panel.style.display="none"; panel.style.padding="10px";
  panel.innerHTML = '<div id="chatlog" style="font:14px/1.4 sans-serif"></div><div style="display:flex;gap:6px;margin-top:8px"><input id="msg" style="flex:1;padding:8px" placeholder="Type..."><button id="send">Send</button></div>';
  document.body.appendChild(panel);

  const log = panel.querySelector("#chatlog");
  const input = panel.querySelector("#msg");
  async function send(){
    const text = input.value.trim(); if(!text) return;
    log.innerHTML += `<div><b>You:</b> ${text}</div>`;
    input.value="";
    try{
      const r = await fetch(`${ORIGIN}/chat/${BOT_SLUG}/`, {
        method:"POST",
        headers:{ "Content-Type":"application/json" },
        body: JSON.stringify({ message: text, session_id: sid })
      });
      const data = await r.json();
      log.innerHTML += `<div><b>Bot:</b> ${String(data.reply||'').replace(/\n/g,'<br>')}</div>`;
    }catch(e){
      log.innerHTML += `<div style="color:red"><b>Error:</b> ${e}</div>`;
    }
    log.scrollTop = log.scrollHeight;
  }
  panel.querySelector("#send").onclick = send;
  input && input.addEventListener('keydown', e=>{ if(e.key==='Enter') send(); });

  btn.onclick = ()=> panel.style.display = panel.style.display==='none' ? 'block':'none';
})();
