#employee's details
payroll_number = input("enter payroll_number:")
name = input("enter name:")
gender = input("enter gender:")
department = input("enter department:")
basic_salary = input("enter basic_salary:")

house_allowance = 6500  #constants
medical_allowance = 5500

#gross pay
gross_pay = basic_salary + house_allowance + medical_allowance

#paye(assumed thresholds)
if gross_pay <= 1000:
    paye_rate = 0.00
elif gross_pay <= 2000:
    paye_rate = 0.04
elif gross_pay <= 3000:
    paye_rate = 0.05
else:
    paye_rate = 0.06
paye = gross_pay * paye_rate

#NHIF(2% gross),NSSF(3% basic)
nhif = 0.02 * gross_pay
nssf = 0.03 * basic_salary

total_deductions = paye + nhif + nssf
net_pay = gross_pay - total_deductions

   #dispalay
print("\n----EMPLOYEE PAYSLIP-----")
print(f"payroll_number:{payroll_number}")
print(f"name:{name}")
print(f"gender:{gender}")
print(f"department:{department}")
print(f"basic_salary:{basic_salary:.2f}")
print(f"house_allowance:{house_allowance:.2f}")
print(f"medical_allowance:{medical_allowance:.2f}")
print(f"gross_pay:{gross_pay:.2f}")
print(f"PAYE(at{paye_rate * 100}%):{paye:.2f}")
print(f"NHIF(2% of gross):{nhif:.2f}")
print(f"NSSF(3% of basic):{nssf:.2f}")
print(f"total_deductions:{total_deductions:.2f}")
print(f"net_pay:{net_pay:.2f}")

