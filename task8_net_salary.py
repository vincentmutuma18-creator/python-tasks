"""Task 8: Net-Salary Calculator Program"""

HOUSE_ALLOWANCE = 6500
MEDICAL_ALLOWANCE = 5500
NHIF_RATE = 0.02   # 2% of gross pay
NSSF_RATE = 0.03   # 3% of basic salary


def calculate_paye(gross):
    """PAYE by gross pay bracket (0%, 4%, 5%, 6%) using if-elif-else.
    NOTE: the task sheet gives no thresholds, so these are assumed.
    Change them here if your instructor specified different ones."""
    if gross <= 20000:
        rate = 0.00
    elif gross <= 40000:
        rate = 0.04
    elif gross <= 60000:
        rate = 0.05
    else:
        rate = 0.06
    return gross * rate, rate


def main():
    # a. Capture employee details
    print("=== EMPLOYEE DETAILS ===")
    payroll_no = input("Payroll number: ")
    name = input("Name: ")
    gender = input("Gender: ")
    department = input("Department: ")
    basic = float(input("Basic salary (Ksh): "))

    # b. Gross pay
    gross = basic + HOUSE_ALLOWANCE + MEDICAL_ALLOWANCE

    # c. PAYE
    paye, rate = calculate_paye(gross)

    # d. NHIF and NSSF
    nhif = gross * NHIF_RATE
    nssf = basic * NSSF_RATE

    # e. Total deductions and net pay
    total_deductions = paye + nhif + nssf
    net_pay = gross - total_deductions

    # f. Formatted output
    line = "=" * 40
    print("\n" + line)
    print("        PAYSLIP".center(40))
    print(line)
    print(f"{'Payroll No':<22}: {payroll_no}")
    print(f"{'Name':<22}: {name}")
    print(f"{'Gender':<22}: {gender}")
    print(f"{'Department':<22}: {department}")
    print("-" * 40)
    print(f"{'Basic Salary':<22}: Ksh {basic:>12,.2f}")
    print(f"{'House Allowance':<22}: Ksh {HOUSE_ALLOWANCE:>12,.2f}")
    print(f"{'Medical Allowance':<22}: Ksh {MEDICAL_ALLOWANCE:>12,.2f}")
    print(f"{'GROSS PAY':<22}: Ksh {gross:>12,.2f}")
    print("-" * 40)
    print(f"{'PAYE (' + str(int(rate * 100)) + '%)':<22}: Ksh {paye:>12,.2f}")
    print(f"{'NHIF (2%)':<22}: Ksh {nhif:>12,.2f}")
    print(f"{'NSSF (3%)':<22}: Ksh {nssf:>12,.2f}")
    print(f"{'TOTAL DEDUCTIONS':<22}: Ksh {total_deductions:>12,.2f}")
    print(line)
    print(f"{'NET PAY':<22}: Ksh {net_pay:>12,.2f}")
    print(line)


if __name__ == "__main__":
    main()
    