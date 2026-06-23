from pydantic import BaseModel
from fastapi import FastAPI
app=FastAPI()
class SalaryRequest(BaseModel):
    experience: float
experience = [
  0.5,1.0,1.5,2.0,2.5,
  3.0,3.5,4.0,4.5,5.0,
  5.5,6.0,6.5,7.0,7.5,
  8.0,8.5,9.0,9.5,10.0,
  10.5,11.0,11.5,12.0,12.5,
  13.0,13.5,14.0,14.5,15.0,
  15.5,16.0,16.5,17.0,17.5,
  18.0,18.5,19.0,19.5,20.0,
  20.5,21.0,21.5,22.0,22.5,
  23.0,23.5,24.0,24.5,25.0,
  25.5,26.0,26.5,27.0,27.5,
  28.0,28.5,29.0,29.5,30.0,
  30.5,31.0,31.5,32.0,32.5,
  33.0,33.5,34.0,34.5,35.0,
  35.5,36.0,36.5,37.0,37.5,
  38.0,38.5,39.0,39.5,40.0
]

salary = [
  22000,25000,28000,31000,34000,
  37000,40000,43000,46000,49000,
  52000,55000,58000,61000,64000,
  67000,70000,73000,76000,79000,
  82000,85000,88000,91000,94000,
  97000,100000,103000,106000,109000,
  112000,115000,118000,121000,124000,
  127000,130000,133000,136000,139000,
  142000,145000,148000,151000,154000,
  157000,160000,163000,166000,169000,
  172000,175000,178000,181000,184000,
  187000,190000,193000,196000,199000,
  202000,205000,208000,211000,214000,
  217000,220000,223000,226000,229000,
  232000,235000,238000,241000,244000,
  247000,250000,253000,256000,259000
]
   
def compute_gradient(exp,sal,w,b):
    m=len(exp)
    df_rw=0
    df_rb=0
    for i in range(m):
        fwb=w*exp[i]+b
        error=fwb-sal[i]
        df_rw+=error*exp[i]
        df_rb+=error
    df_rw/=m       
    df_rb/=m
    return df_rw,df_rb

def gradient_descent(exp,sal):
    alpha=0.0001
    w=0
    b=0
    iteration=100000
     
    for i in range(iteration):
        df_rw,df_rb=compute_gradient(exp,sal,w,b)
        w=w-alpha*df_rw
        b=b-alpha*df_rb
        if i%100==0:
            print(w,b)
    
    return w,b

def cost_function(exp,sal,years):
    w,b=gradient_descent(exp,sal)
    print("Final w =", w)
    print("Final b =", b)

    return w*years+b

@app.post("/predict")
def predict(data: SalaryRequest):

    prediction = cost_function(
        experience,
        salary,
        data.experience
    )
    return {
        "predictedSalary": round(prediction)
    }


if __name__=="__main__":
   import uvicorn
   uvicorn.run(app, host="0.0.0.0", port=5001)
   