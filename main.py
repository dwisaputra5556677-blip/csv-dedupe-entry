import os
ENTRY = """import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'fs';
mkdirSync('/output',{recursive:true});
for(const f of readdirSync('/input')){
 if(!f.endsWith('.in'))continue;
 const lines=readFileSync('/input/'+f,'utf8').split('\\n');
 if(lines.at(-1)==='')lines.pop();
 const seen=new Set(),out=[];
 for(let i=0;i<lines.length;i++){
  const line=lines[i].replace(/\\r$/,'');
  if(i===0||!seen.has(line)){out.push(line);if(i)seen.add(line);}
 }
 writeFileSync('/output/'+f.slice(0,-3)+'.out',out.join('\\n')+'\\n');
}"""
def validate(entry):
    assert 1 <= len(entry) <= 1000, "gate 1-1000 chars"
    assert entry.strip(), "entry must not be blank"
    assert "readdirSync" in entry, "node program reads input dir"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
