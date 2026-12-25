const API_BASE=window.API_BASE||"http://localhost:8000";
async function api(path,options={}){const r=await fetch(API_BASE+path,{headers:{"Content-Type":"application/json"},...options});if(!r.ok){const b=await r.json().catch(()=>({}));throw new Error(b.detail||`Request failed (${r.status})`)}return r.status===204?null:r.json()}
const el=id=>document.getElementById(id);
function cell(row,value){const td=document.createElement("td");td.textContent=value;row.appendChild(td);return td}
async function refresh(){
 try{
  const [patients,appointments]=await Promise.all([api("/patients"),api("/appointments")]);
  el("patient-count").textContent=patients.length;el("appointment-count").textContent=appointments.length;el("scheduled-count").textContent=appointments.filter(a=>a.status==="Scheduled").length;
  const pt=el("patients");pt.innerHTML="";
  if(!patients.length)pt.innerHTML='<tr><td colspan="5">No patients registered.</td></tr>';
  patients.forEach(p=>{const tr=document.createElement("tr");[p.full_name,p.date_of_birth,p.email,p.phone].forEach(v=>cell(tr,v));const td=cell(tr,"");const b=document.createElement("button");b.className="small";b.textContent="Delete";b.onclick=async()=>{if(confirm("Delete this fictional patient?")){try{await api(`/patients/${p.id}`,{method:"DELETE"});refresh()}catch(e){el("patient-message").textContent=e.message}}};td.appendChild(b);pt.appendChild(tr)});
  const at=el("appointments");at.innerHTML="";
  if(!appointments.length)at.innerHTML='<tr><td colspan="7">No appointments scheduled.</td></tr>';
  appointments.forEach(a=>{const tr=document.createElement("tr");[a.patient_name,a.doctor_name,a.department,a.appointment_date,a.appointment_time,a.status].forEach(v=>cell(tr,v));const td=cell(tr,"");const b=document.createElement("button");b.className="small";b.textContent="Complete";b.disabled=a.status!=="Scheduled";b.onclick=async()=>{try{await api(`/appointments/${a.id}/status?status=Completed`,{method:"PATCH"});refresh()}catch(e){el("appointment-message").textContent=e.message}};td.appendChild(b);at.appendChild(tr)});
 }catch(e){el("patient-message").textContent=`Could not reach API: ${e.message}. Is the backend running?`}
}
el("patient-form").addEventListener("submit",async e=>{e.preventDefault();const d=Object.fromEntries(new FormData(e.currentTarget));try{await api("/patients",{method:"POST",body:JSON.stringify(d)});e.currentTarget.reset();el("patient-message").textContent="Patient registered.";refresh()}catch(err){el("patient-message").textContent=err.message}});
el("appointment-form").addEventListener("submit",async e=>{e.preventDefault();const d=Object.fromEntries(new FormData(e.currentTarget));try{await api("/appointments",{method:"POST",body:JSON.stringify(d)});e.currentTarget.reset();el("appointment-message").textContent="Appointment scheduled.";refresh()}catch(err){el("appointment-message").textContent=err.message}});
refresh();
