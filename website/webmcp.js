(function(){
var mc=document.modelContext||navigator.modelContext;
if(!mc||!mc.registerTool)return;
var data={"company": "PT Solusindo Total Teknikatama", "about": "Zoho Authorized Partner and system integrator in Jakarta since 2000: Zoho, ERP integration, omnichannel, cloud migration and analytics.", "services": [{"name": "Zoho Implementation", "description": "Setup, data migration, training and go-live support for Zoho CRM, Books, Desk, People, Campaigns and Zoho One."}, {"name": "ERP and System Integration", "description": "API integration between ERP and business applications."}, {"name": "Payment Integration", "description": "Online and offline channels connected to digital payment providers, including QRIS."}, {"name": "Omnichannel", "description": "WhatsApp, email, web, marketplaces and 3CX call center in one service flow."}, {"name": "Cloud Migration", "description": "Planning, execution and security for moves to Google Cloud or another provider."}, {"name": "Analytics and Managed IT", "description": "SAS analytics, dashboards and ITIL-based IT support."}], "stories": [{"client": "PT Asuransi Jiwa Taspen (Taspen Life)", "solution": "Zoho Desk, chatbot integration and automation", "result": "30% improvement in service SLA efficiency", "url": "https://solusindotama.com/case-studies/taspen-life-zoho-desk-omnichannel/"}], "contact": {"email": "marketing@sttindo.com", "telephone": "+62-21-294-91975", "whatsapp": "https://wa.me/6287815055127", "address": "The City Tower Level 12, Jl. MH Thamrin No. 81, Jakarta 10310, Indonesia"}};
[["get_services","List the services STT Solusindo offers.","services"],
 ["get_success_stories","List STT Solusindo's published client success stories.","stories"],
 ["get_contact","Get STT Solusindo's email, phone, WhatsApp and office address.","contact"]].forEach(function(t){
 try{var r=mc.registerTool({name:t[0],description:t[1],inputSchema:{type:"object",properties:{},additionalProperties:false},
  annotations:{readOnlyHint:true},
  execute:async function(){return{content:[{type:"text",text:JSON.stringify(data[t[2]])}]}}});
  if(r&&r.catch)r.catch(function(){})}catch(e){}
});
})();
