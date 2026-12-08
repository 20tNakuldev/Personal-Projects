while(True):
	print("    {#}  Welcome to THE  CALCULATOR by BeastN!\n")
	print("Please select your sign from these to initiate calculating:\n") 
	print("    ∆    + for Addition")
	print("    ∆    * for Multiplication")
	print("    ∆     - for Subtraction")
	print("    ∆     / for Division")
	print("    ∆    % for Percentage\n")
			
	print("  (*) ENTER YOUR SIGN:\n")
	inp_num3 = input()
	print("  (*) ENTER YOUR FIRST NUMBER:\n")
	inp_num1 = int(input())
	print("  (*) ENTER YOUR SECOND NUMBER:\n")
	inp_num2 = int(input())
	var = "  [✓] YOUR ANSWER IS :\n"
	print(var)
	if inp_num3 == '+' :
		num4 = inp_num1 + inp_num2
		print(num4)
	elif inp_num3 == '-' :
		sub = inp_num1 - inp_num2
		print(sub)
	elif inp_num3 == '*' :
		mul = inp_num1 * inp_num2
		print(mul)
	elif inp_num3 == '/' :
		div = inp_num1/inp_num2
		print(div)
	elif inp_num3 == '%' :
		per = inp_num1%inp_num2
		print(per)
	else :
		print("  [><] ERROR! PLEASE CHECK YOUR INPUT.[><]")
	print("  DO YOU WANT TO CALCULATE AGAIN:\n")
	print("   Type 'y' for YES or 'n' for NO\n")
	tick = input()
	if tick == "n":
		break
	elif tick == "y":
		continue
	else :
		print(" !!PLEASE ENTER CORRECT WORD!!")
