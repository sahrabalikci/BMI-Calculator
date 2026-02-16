import tkinter

window = tkinter.Tk()
window.title("BMI calculator")
window.minsize(400, 300)

my_label = tkinter.Label(text="enter your height", width=20)
my_label.pack()

entry_height = tkinter.Entry(width=20)
entry_height.pack()

my_label2 = tkinter.Label(text="enter your weight", width=20)
my_label2.pack()

entry_weight = tkinter.Entry(width=20)
entry_weight.pack()

result=tkinter.Label(text="", width=30)
result.pack()


def calculate():
    your_height = entry_height.get().strip()
    your_weight = entry_weight.get().strip()

    if your_height=="" or your_weight=="":
        result.config(text="Please enter your height and weight!!", fg="red")
        return

    h=float(your_height)/100
    w=float(your_weight)
    bmi=w/(h**2)

    if bmi<18.5:
        bmi_status= "you are underweight"
    elif 18.5<=bmi<=25:
        bmi_status= "you are normal"
    elif 25<=bmi<=29.9:
        bmi_status = "you are overweight"
    elif 30<=bmi<=34.9:
        bmi_status= "you are obese in class 1"
    elif 35<=bmi<=39.9:
        bmi_status= "you are obese in class 2"
    else:
        bmi_status= "you are extreme obese"

    result.config(text=f"your BMI is : {round(bmi)}\n{bmi_status}", fg="darkblue")

calculate_button=tkinter.Button(text="calculate", command=calculate)
calculate_button.pack()




window.mainloop()