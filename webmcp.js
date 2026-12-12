(function(){
var mc=document.modelContext||navigator.modelContext;
if(!mc||!mc.registerTool)return;
var src=new URL('agent-data.json',document.currentScript.src);
[["get_services","List the services STT Solusindo offers.","services"],
 ["get_success_stories","List STT Solusindo's published client success stories.","stories"],
 ["get_contact","Get STT Solusindo's email, phone, WhatsApp and office address.","contact"]].forEach(function(t){
 try{var r=mc.registerTool({name:t[0],description:t[1],inputSchema:{type:"object",properties:{},additionalProperties:false},
  annotations:{readOnlyHint:true},
  execute:async function(){var d=await (await fetch(src)).json();return{content:[{type:"text",text:JSON.stringify(d[t[2]])}]}}});
  if(r&&r.catch)r.catch(function(){})}catch(e){}
});
})();
