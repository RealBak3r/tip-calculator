#DONE IN 21 MINUTES AND 39 SECONDS



def converter(total_amm,start_conv,end_conv):
    RATE = {
    "USD": 1,
    "CAD": 1.38,
    "EUR": 0.85,
    "GBP": 0.74
    }


    if start_conv == "USD":
        for k,v in RATE.items():
            if k == end_conv:
                total_amm = total_amm * v
                return total_amm
    else:
        for k,v in RATE.items():
            if k == start_conv:
                total_amm = total_amm / v
                for x,y in RATE.items():
                    if x == end_conv:
                        total_amm = total_amm * y
                        return total_amm
                
    
            

def main():
    total_amm = float(input("waht is the total amount?: \n"))
    start_conv = input("which Currency do you have ? (IN CAPTIAL 3 LETTER): \n")
    end_conv = input("waht is the Currency you want? (IN CAPTIAL 3 LETTER): \n")
    result = converter(total_amm,start_conv,end_conv)
    print(result)


if __name__ == "__main__":
    main()