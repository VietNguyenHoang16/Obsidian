const {Plugin,Notice,setIcon}=require("obsidian")
const path="Sổ tay cấu trúc Native.md"
module.exports=class NativeAudio extends Plugin {
 onload(){
  this.speed=1
  this.mode=0
  this.seq=0
  this.registerEvent(this.app.workspace.on("file-open",()=>this.stop()))
  this.registerMarkdownPostProcessor((el,ctx)=>{
   if(ctx.sourcePath!==path)return
   for(const node of el.querySelectorAll("code,li em")){
    if(node.closest("pre,a,button,.callout[data-callout=warning]")||node.nextElementSibling?.classList.contains("lf-play"))continue
    const example=node.tagName==="EM"
    const link=node.nextElementSibling
    const fallback=link?.tagName==="A" && link.textContent.includes("🔊")
    if(example && !(fallback?link.nextElementSibling:link)?.textContent.trim().startsWith("("))continue
    let t=node.textContent.trim().replace(/\s+/g," ").replace(/ \+ V$/,"").replace(/\.\.\.$/,"")
    if(!/^[a-z]/i.test(t)||/[^\x20-\x7e’“”–—…]/.test(t)||t.includes("/")||t==="I don't understand clearly")continue
    const b=document.createElement("button")
    b.className="lf-play clickable-icon"
    b.style.cssText="display:inline-flex;vertical-align:middle;min-width:30px;min-height:30px;padding:4px;color:var(--interactive-accent)"
    b.setAttribute("aria-label","Nghe "+t)
    b.dataset.speech=t
    if(example)b.dataset.example="1"
    setIcon(b,"volume-2")
    b.onclick=e=>{
     e.stopPropagation()
     if(this.active===b)return this.stop()
     const root=b.closest(".markdown-preview-view")||el
     const list=this.mode===3?[b,...Array.from(root.querySelectorAll('.lf-play[data-example]')).filter(x=>b.compareDocumentPosition(x)&4)]:[b]
     this.stop()
     this.play(list,this.seq,0)
    }
    if(fallback){link.hidden=true;link.classList.add("lf-fallback")}
    node.after(b)
   }
   for(const h of el.querySelectorAll("h2")){
    if(h.nextElementSibling?.classList.contains("lf-controls"))continue
    const bar=document.createElement("div")
    bar.className="lf-controls"
    bar.style.cssText="display:flex;gap:6px;flex-wrap:wrap;margin:8px 0"
    const add=(label,fn)=>{
     const b=document.createElement("button")
     b.textContent=label
     b.onclick=fn
     bar.append(b)
    }
    add("Nghe",()=>{this.stop();this.mode=(this.mode+1)%4;this.sync()})
    add("1×",()=>{this.speed=this.speed===1?0.75:this.speed===0.75?1.25:1;this.sync()})
    add("■ Dừng",()=>this.stop())
    h.after(bar)
    this.sync([bar])
   }
  })
 }
 sync(bars=document.querySelectorAll(".lf-controls")){
  for(const bar of bars){
   bar.children[0].textContent=["Nghe","Lặp 3 lần","Shadowing","Tự phát"][this.mode]
   bar.children[1].textContent=this.speed+"×"
  }
 }
 stop(){
  this.seq++
  clearTimeout(this.timer)
  if(this.active){
   setIcon(this.active,"volume-2")
   this.active=null
   window.speechSynthesis?.cancel()
  }
 }
 play(list,id,n){
  if(id!==this.seq)return
  const b=list[0]
  if(!b?.isConnected)return this.stop()
  const t=b.dataset.speech
  const fail=()=>{
   if(id!==this.seq)return
   this.stop()
   const f=document.createDocumentFragment()
   f.append("Không phát được giọng Anh trên máy. ")
   const a=document.createElement("a")
   a.textContent="Mở Google Dịch để nghe (gửi câu này cho Google)"
   a.href="https://translate.google.com/?sl=en&tl=vi&text="+encodeURIComponent(t)
   a.target="_blank"
   f.append(a)
   new Notice(f,10000)
  }
  try{
   const s=window.speechSynthesis
   const u=new SpeechSynthesisUtterance(t)
   u.lang="en-US"
   u.rate=this.speed
   const voices=s.getVoices().filter(v=>/^en[-_]US/i.test(v.lang))
   const v=voices.find(v=>v.localService&&/natural|enhanced/i.test(v.name))||voices.find(v=>v.localService)
   if(v)u.voice=v
   this.active=b
   setIcon(b,"square")
   let start=Date.now()
   this.timer=setTimeout(fail,9000)
   u.onstart=()=>{if(id===this.seq){clearTimeout(this.timer);start=Date.now()}}
   u.onerror=fail
   u.onend=()=>{
    if(id!==this.seq)return
    clearTimeout(this.timer)
    const shadow=this.mode===2
    if(n<[1,3,2,1][this.mode]-1)
     this.timer=setTimeout(()=>this.play(list,id,n+1),shadow?Math.max(1800,Date.now()-start+700):500)
    else{
     setIcon(b,"volume-2")
     this.active=null
     if(list.length>1)this.timer=setTimeout(()=>this.play(list.slice(1),id,0),550)
    }
   }
   s.speak(u)
  }catch{fail()}
 }
 onunload(){
  this.stop()
  document.querySelectorAll(".lf-fallback").forEach(a=>{a.hidden=false;a.classList.remove("lf-fallback")})
  document.querySelectorAll(".lf-controls,.lf-play").forEach(x=>x.remove())
 }
}