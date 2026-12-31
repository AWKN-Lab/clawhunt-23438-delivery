from pathlib import Path
import re

def verify_documents(texts):
    def section(doc, name, words):
        body=texts[doc]
        match=list(re.finditer(r'(?m)^##[ \t]+' + re.escape(name) + r'[ \t]*$', body))
        if len(match)!=1:
            raise ValueError(doc + ': ' + name)
        text=re.split(r'(?m)^#{1,2}[ \t]+', body[match[0].end():], maxsplit=1)[0].strip()
        if not text or any(word not in text for word in words):
            raise ValueError(doc + ': ' + name)
    section('verifier-task.md','任务', ('+15°','answer.blend','第 1 帧','发髻'))
    section('verifier-task.md','操作入口', ('Controls','Turn_deg','15','重新打开'))
    section('verifier-task.md','判定', ('0.05°','+15°','−15°','调回 0'))
    rights=texts['RIGHTS.md'].splitlines()
    if not rights or not rights[0].startswith('本单自制工程、原创素材及随附代码，授权买方用于 AI 模型训练、评测、内部分析、改写加工与改编造题。'):
        raise ValueError('RIGHTS.md: 授权范围')
    if '# 来源与授权｜写实女性角色' not in rights or not any('空场景' in row for row in rights[1:]):
        raise ValueError('RIGHTS.md: 来源')
    section('README.md','文件清单', ('写实女性角色.blend','check_gt.py','verifier-task.md','RIGHTS.md','01-full.png','05-back.png'))
    section('README.md','参数与复位', ('Turn_deg','Wool_roughness','Trouser_press','Pocket_depth','复位'))
    section('README.md','编辑与资源', ('骨架','材质','节点','采样'))
    section('README.md','核对方法与实测', ('2026-12-23','PASS objects','PASS parameters','PASS packed-resources'))
    section('README.md','场景对象清单', ('Pullover','Trousers','Head','Controls'))

def check_documents():
    root=Path(__file__).resolve().parent
    try:
        verify_documents({k:(root/k).read_text(encoding='utf8') for k in ('RIGHTS.md','README.md','verifier-task.md')})
    except (OSError, UnicodeError, ValueError) as error:
        label=error.args[0] if type(error) is ValueError else '无法读取随附的说明文件'
        print('FAIL documents',label,flush=True)
        raise SystemExit(1)

if __name__=='__main__':
    check_documents()

    import bpy,sys
    s=bpy.context.scene;r=s.objects.get('Controls')
    names=['Head','Hoop','Knot','Boot1','Trousers','Pullover','Eye','Cuff','Outsole','Welt','Neck rib','Swept']
    def test(k,ok):
     print(('PASS ' if ok else 'FAIL ')+k)
     if not ok:sys.exit(1)
    test('objects',r is not None and r.type=='ARMATURE' and all(n in s.objects for n in names))
    def read(v):
     r['Turn_deg']=float(v);r.update_tag();bpy.context.view_layer.update()
     dg=bpy.context.evaluated_depsgraph_get()
     return [s.objects[n].evaluated_get(dg).data.vertices[0].co.copy() for n in names[:7]]
    start=r['Turn_deg']
    try:
     a=read(0);d=read(15);c=read(0)
     diff=[(u-v).length for u,v in zip(a,d)]
     ok=min(diff[:3]+diff[-1:])>.002 and max(diff[3:6])<1e-6 and max((u-v).length for u,v in zip(a,c))<1e-6
    finally:read(start)
    test('parameters',ok)
    test('packed-resources',not bpy.utils.blend_paths(packed=False))
