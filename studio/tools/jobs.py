import sys
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
s = Studio()
for j in sys.argv[1:]: print(j, s.text(s.tool("wait_job_finished", {"jobId": j, "timeout": 40}))[:700])
print(s.luau('local o={} for _,m in workspace:GetChildren() do table.insert(o,m.ClassName.." "..m.Name..(m:IsA("Model") and " "..tostring(m:GetExtentsSize()).." @"..tostring(m:GetPivot().Position) or "")) end return table.concat(o,"\\n")'))
s.close()
