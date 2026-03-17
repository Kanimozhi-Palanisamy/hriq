{% extends "base.html" %}
{% block title %}Employees{% endblock %}
{% block content %}
<div class="topbar">
  <div><div class="topbar-title">Employee Directory</div><div class="topbar-sub">Manage staff with live ML metrics</div></div>
  <div style="display:flex;gap:8px;">
    <select id="dept-filter" style="width:140px;" onchange="loadEmployees()">
      <option value="">All Departments</option>
      <option>Engineering</option><option>Sales</option><option>HR</option><option>Finance</option><option>Marketing</option>
    </select>
    <select id="risk-filter" style="width:130px;" onchange="loadEmployees()">
      <option value="">All Risk Levels</option>
      <option value="High">High Risk</option><option value="Medium">Medium Risk</option><option value="Low">Low Risk</option>
    </select>
    <button class="btn btn-primary btn-sm" onclick="openModal()">+ Add Employee</button>
  </div>
</div>
<div class="page-body">
  <div class="card">
    <div style="overflow-x:auto;max-height:72vh;overflow-y:auto;">
      <table>
        <thead>
          <tr><th>Employee</th><th>Department</th><th>Experience</th><th>Salary</th><th>Performance</th><th>Attrition Risk</th><th>Anomaly</th><th>Actions</th></tr>
        </thead>
        <tbody id="emp-tbody"><tr><td colspan="8" style="text-align:center;color:var(--muted);padding:30px;">Loading…</td></tr></tbody>
      </table>
    </div>
  </div>
</div>

<!-- Add/Edit Modal -->
<div class="modal-overlay" id="emp-modal">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title" id="modal-title">Add Employee</div>
      <button class="close-btn" onclick="closeModal()">✕</button>
    </div>
    <form onsubmit="saveEmployee(event)">
      <input type="hidden" id="emp-id">
      <div class="two-col">
        <div class="form-group"><label>Full Name *</label><input id="f-name" required placeholder="e.g. Arjun Mehta"></div>
        <div class="form-group"><label>Department *</label>
          <select id="f-dept"><option>Engineering</option><option>Sales</option><option>HR</option><option>Finance</option><option>Marketing</option></select>
        </div>
        <div class="form-group"><label>Age</label><input type="number" id="f-age" value="28" min="18" max="65"></div>
        <div class="form-group"><label>Experience (Years)</label><input type="number" id="f-exp" value="3" min="0" max="40"></div>
        <div class="form-group"><label>Salary (₹ LPA)</label><input type="number" id="f-sal" value="7" min="1" max="100" step="0.5"></div>
        <div class="form-group"><label>Education</label>
          <select id="f-edu"><option value="1">High School</option><option value="2" selected>Bachelor's</option><option value="3">Master's</option><option value="4">PhD</option></select>
        </div>
        <div class="form-group"><label>Job Satisfaction (1–5)</label><input type="number" id="f-sat" value="3" min="1" max="5"></div>
        <div class="form-group"><label>Overtime</label>
          <select id="f-ot"><option value="0">No</option><option value="1">Yes</option></select>
        </div>
        <div class="form-group"><label>Attendance %</label><input type="number" id="f-att" value="92" min="0" max="100"></div>
        <div class="form-group"><label>Training Hours/Year</label><input type="number" id="f-train" value="30" min="0"></div>
        <div class="form-group"><label>Projects Completed</label><input type="number" id="f-proj" value="5" min="0"></div>
        <div class="form-group"><label>No. of Companies</label><input type="number" id="f-numco" value="2" min="0" max="20"></div>
      </div>
      <div style="display:flex;gap:10px;margin-top:8px;">
        <button type="submit" class="btn btn-primary" style="flex:1;">Save Employee</button>
        <button type="button" class="btn btn-outline" onclick="closeModal()">Cancel</button>
      </div>
    </form>
  </div>
</div>
{% endblock %}
{% block scripts %}
<script>
let allEmps=[];
async function loadEmployees(){
  const dept=document.getElementById('dept-filter').value;
  const risk=document.getElementById('risk-filter').value;
  let url='/api/employees?';
  if(dept) url+='dept='+dept+'&';
  if(risk) url+='risk='+risk+'&';
  const data=await fetch(url).then(r=>r.json());
  allEmps=data;
  const tb=document.getElementById('emp-tbody');
  if(!data.length){tb.innerHTML='<tr><td colspan="8" style="text-align:center;color:var(--muted);padding:30px;">No employees found</td></tr>';return;}
  tb.innerHTML=data.map((e,i)=>`
    <tr>
      <td><span class="avatar" style="background:${AVC[i%6]}22;color:${AVC[i%6]};">${initials(e.name)}</span><strong>${e.name}</strong></td>
      <td><span class="badge badge-purple">${e.department}</span></td>
      <td>${e.experience} yrs</td>
      <td style="font-family:'Space Grotesk',sans-serif;font-weight:600;">₹${e.salary}L</td>
      <td>
        <span style="color:${perfColor(e.performance)};font-weight:600;">${e.performance}</span><span style="color:var(--muted);">/100</span>
        <div class="risk-bar"><div class="risk-fill" style="width:${e.performance}%;background:${perfColor(e.performance)};"></div></div>
      </td>
      <td>
        <span style="color:${riskColor(e.attrition_risk)};font-weight:600;">${e.attrition_risk}%</span>
        <div class="risk-bar"><div class="risk-fill" style="width:${e.attrition_risk}%;background:${riskColor(e.attrition_risk)};"></div></div>
      </td>
      <td>${e.attrition_risk>=60?'<span class="badge badge-red">⚠ High Risk</span>':e.attrition_risk>=30?'<span class="badge badge-amber">Medium</span>':'<span class="badge badge-green">✓ Low</span>'}</td>
      <td style="display:flex;gap:6px;">
        <button class="btn btn-outline btn-sm" onclick="editEmployee(${e.id})">Edit</button>
        <button class="btn btn-danger btn-sm" onclick="deleteEmployee(${e.id},'${e.name}')">Del</button>
      </td>
    </tr>`).join('');
}

function openModal(){ document.getElementById('emp-modal').classList.add('open'); document.getElementById('modal-title').textContent='Add Employee'; document.getElementById('emp-id').value=''; }
function closeModal(){ document.getElementById('emp-modal').classList.remove('open'); }

function editEmployee(id){
  const e=allEmps.find(x=>x.id===id); if(!e) return;
  document.getElementById('modal-title').textContent='Edit Employee';
  document.getElementById('emp-id').value=e.id;
  document.getElementById('f-name').value=e.name;
  document.getElementById('f-dept').value=e.department;
  document.getElementById('f-age').value=e.age;
  document.getElementById('f-exp').value=e.experience;
  document.getElementById('f-sal').value=e.salary;
  document.getElementById('f-edu').value=e.education;
  document.getElementById('f-sat').value=e.satisfaction;
  document.getElementById('f-ot').value=e.overtime;
  document.getElementById('f-att').value=e.attendance;
  document.getElementById('f-train').value=e.training_hrs;
  document.getElementById('f-proj').value=e.projects;
  document.getElementById('f-numco').value=e.num_companies;
  document.getElementById('emp-modal').classList.add('open');
}

async function saveEmployee(ev){
  ev.preventDefault();
  const id=document.getElementById('emp-id').value;
  const body={
    name:document.getElementById('f-name').value,
    department:document.getElementById('f-dept').value,
    age:document.getElementById('f-age').value,
    experience:document.getElementById('f-exp').value,
    salary:document.getElementById('f-sal').value,
    education:document.getElementById('f-edu').value,
    satisfaction:document.getElementById('f-sat').value,
    overtime:document.getElementById('f-ot').value,
    attendance:document.getElementById('f-att').value,
    training_hrs:document.getElementById('f-train').value,
    projects:document.getElementById('f-proj').value,
    num_companies:document.getElementById('f-numco').value,
  };
  const url=id?`/api/employees/${id}`:'/api/employees';
  const method=id?'PUT':'POST';
  const res=await fetch(url,{method,headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  if(res.ok){ closeModal(); loadEmployees(); toast(id?'Employee updated!':'Employee added!'); }
  else toast('Error saving employee','var(--red)');
}

async function deleteEmployee(id,name){
  if(!confirm(`Delete ${name}?`)) return;
  const res=await fetch(`/api/employees/${id}`,{method:'DELETE'});
  if(res.ok){ loadEmployees(); toast(`${name} deleted`,'var(--amber)'); }
}

loadEmployees();
</script>
{% endblock %}
