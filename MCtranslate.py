"""
测试所用运行环境:Python 3.10
代码编写:B站@我的世界浮流
请注意,translate函数有七个关键字参数,分别是start(起始数)、end(终止数)、step(取数步长,默认为1)、name(记分板名称,默认为test)、endl(每次输出结尾,默认为空,如果想让代码看得更清楚逻辑更清晰,请设置为换行符(\n)!)、coat(是否自带{"rawtext":[]}这个外壳,默认为1,可以填1(是)或0(否))、texts(不同的值所显示的内容,一个列表,有(end-start+1)/step且向下取整项,第k项对应值为start+(k-1)*step时的文字,默认为[str(i) for i in range(start,end+1,step)])
读完后,请将下方代码的read=0改成read=1"""
read=1
"""
开发者提示:
本项目由本人开发的0~n的不可设置起始数与步长版本改编,所以使用列表来存储即将输出的每个数
改编的时候作者自己也被translate的恶心逻辑搞晕了,所以逻辑写得非常渣,如果有大佬想改编请私信我谢谢
"""
"""endl='\n'
def start():
    print('{"rawtext":[',end=endl)
def ceil(x:int):
    return (x if x%1==0 else (x//1)+1)
n=input("请输入选择数(0~n):")
name=input("请输入记分板名称：")
try:
    n=int(n)
except:
    print("请输入自然数！")
    exit(0)
start()
k=0
ending=0
# '+name+' => '+name+'
for i in range(1,int(ceil((n+1)/4)+1)):
    if k>n:
        break
    copyk1=k
    print('{"translate":"%%'+str(min(n-k+2,5))+'","with":{"rawtext":[',end=endl)
    for j in range(4):
        if k>n:break
        if k==0:
            print('{"selector":"@s[scores={'+name+'=0}]"},',end=endl)
        else:
            print('{"selector":"@s[scores={'+name+'=0..'+str(k)+'}]"},',end=endl)
        k+=1
    copyk2=k
    k=copyk1
    for j in range(4):
        if k>n:
            break;
        douhao=',' if k!=n else ''
        print('{"text":"'+str(k)+'"}'+douhao,end=endl)
        k+=1
    k=copyk2
    ending+=1
print("]}",end=endl)
print('}]}'*ending)"""
import copy
if read==0:
    print("Error by MCtranslate:请先阅读库提示再使用!")
    exit(0)
def ceil(x:int):
    return (x if x%1==0 else (x//1)+1)
def translate(start=-1,end=-1,step=1,name="test",endl="",coat=1,texts=-1):
    if start==-1:
        print("Error by MCtranslate:缺失参数\"start\"(起始数)!")
        exit(0)
    if end==-1:
        print("Error by MCtranslate:缺失参数\"end\"(终止数)!")
        exit(0)
    if coat != 0 and coat != 1:
        print("Error by MCtranslate:参数\"coat\"不符合要求(只能为0或1,详见库使用说明)!")
        exit(0)
    outputlist=[i for i in range(start,end+1,step)]
    if isinstance(texts,list) and len(texts)!=len(outputlist):
        print("Error by MCtranslate:参数\"texts\"不符合要求(项数不符合要求,详见库使用说明)!")
        exit(0)
    elif texts!=-1:
        print("Error by MCtranslate:参数\"texts\"不符合要求(需为一个列表,详见库使用说明)!")
        exit(0)
    if isinstance(texts,int):
        textslist=copy.deepcopy(outputlist)
    else:
        textslist=texts
    k=0
    first=0
    ending=0
    if coat:
        re='''{"rawtext":['''
        re+=endl
    else:
        re=''''''
    for i in range(1,int(ceil((len(outputlist))/4)+1)):
        if k>len(outputlist)-1:
            break
        copyk1=k
        re+='{"translate":"%%'+str(min(len(outputlist)-1-k+2,5))+'","with":{"rawtext":['
        re+=endl
        for j in range(4):
            if k>len(outputlist)-1:
                break
            if first==0:
                re+='{"selector":"@s[scores={'+name+'='+str(outputlist[0])+'}]"},'
                re+=endl
                first=1
            else:
                re+='{"selector":"@s[scores={'+name+'='+str(outputlist[0])+'..'+str(outputlist[k])+'}]"},'
                re+=endl
            k+=1
        copyk2=k
        k=copyk1
        for j in range(4):
            if k>len(outputlist)-1:
                break;
            douhao=',' if k!=len(outputlist)-1 else ''
            re+='{"text":"'+str(textslist[k])+'"}'+douhao
            re+=endl
            k+=1
        k=copyk2
        ending+=1
    re+="]}"
    re+=endl
    re+='}]}'*ending
    if coat==0:
        re=re[:-2]
    #print(outputlist)
    return re
#print(translate(1,22,3))
