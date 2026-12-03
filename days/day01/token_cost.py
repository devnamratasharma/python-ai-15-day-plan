USD_TO_INR = 84

input_token =int(input("Input tokens: "))
output_token =int(input("Output tokens: "))

input_price =float(input("Input price: "))
output_price =float(input("Output price: "))


input_cost = input_token / 1_000_000 * input_price      # 12000/1000000*3  = 0.036
output_cost = output_token / 1_000_000 * output_price   # 800/1000000*15   = 0.012
total_cost = input_cost + output_cost

print(f"Request cost: ${total_cost:.2f} (₹{total_cost * USD_TO_INR:.2f})")


