class Solution:
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return "empty"
        s="4#".join(strs)
        return s

    def decode(self, s: str) -> List[str]:
        if(s=='empty'):
            return []
        for i in s:
            if i:
                ans=s.split("4#")
                return ans
        return [""]

  '''#tried different encoding scheme:
  def encode(self, strs: List[str]) -> str:
        if not strs:
            return "empty"
        enc=[]
        for i in strs:
            if i:
                if(i[-1].isalpha()==True):
                    flag=0
                    for a in range(len(i)):
                        if(i[a].isalpha()==False):
                            flag=1
                            break
                    if flag==0:
                        enc.append(i[:-1]+str(ord(i[-1])))
                    else:
                        enc.append(i[:]+"$")
                else:
                    enc.append(i[:]+"$")
            else:
                enc.append("")
        s="#55#".join(enc)
        return s

    def decode(self, s: str) -> List[str]:
        if(s=="empty"):
            return []
        l=s.split('#55#')
        ans=[]
        for i in l:
            if i:
                if(i[-1]=="$"):
                    ans.append(i[:-1])
                elif(i and i[-1]!="$"):
                    j=len(i)-1
                    if(i[j].isdigit()):
                        num=0
                        while(j>=0 and i[j].isdigit()):
                            j=j-1
                        num=int(i[j+1:])
                        ans.append(i[:j+1]+chr(num))
            else:
                ans.append("")
                
        return ans
