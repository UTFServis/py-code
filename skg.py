import random 
sum_me = 0
sum_pc = 0
harekatha = ['sang' , 'kagaz' , 'geichi']

while True :
    me = input('''sang => 1
kaghaz => 2
geichi => 3 
=>''')

    pc = random.choice(harekatha)
    print('')
    # *****************************************************
    if me  == '1' and pc == 'sang' :
        print('mosavi')
        print(f'me => sang   pc => sang')
        print(f'me => {sum_me}   and   pc => {sum_pc} \n')
    elif me == '1' and pc == 'kagaz' :
        sum_pc += 1
        print(f'me => sang   pc => kagaz')
        print(f'me => {sum_me}   and   pc => {sum_pc}\n')
    elif me == '1' and pc == "geichi" :
        sum_me += 1
        print(f'me => sang   pc => geichi')
        print(f'me => {sum_me}   and   pc => {sum_pc}\n')
    # *****************************************************
    elif me == '2' and pc == 'sang' :
        sum_me += 1
        print(f'me => kagaz   pc => sang')
        print(f'me => {sum_me}   and   pc => {sum_pc}\n')
    elif me == '2' and pc == "kagaz" :
        print('mosavi')
        print(f'me => kagaz   pc => kagaz')
        print(f'me => {sum_me}   and   pc => {sum_pc}\n')
    elif me == '2' and pc == "geichi" :
        sum_pc += 1
        print(f'me => kagaz   pc => geichi')
        print(f'me => {sum_me}   and   pc => {sum_pc}\n')
    # *****************************************************
    elif me == '3' and pc =='sang' :
        sum_pc += 1
        print(f'me => geichi   pc => sang')
        print(f'me => {sum_me}   and   pc => {sum_pc}\n')
    elif me == '3' and pc == 'kagaz' :
        sum_me += 1
        print(f'me => geichi   pc => kagaz')
        print(f'me => {sum_me}   and   pc => {sum_pc}\n')
    elif me == '3' and pc == "geichi" :
        print('mosavi') 
        print(f'me => geichi   pc => geichi')
        print(f'me => {sum_me}   and   pc => {sum_pc}\n')
    else :
        print('what ????\n')
    # **********************************************************************************
    if sum_me == 5 :
        print('winner => you')
        break
    elif sum_pc ==5 :
        print('winner => pc')
        break
