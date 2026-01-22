def reverse_words(s):
    ans=""
    n=len(s)
    for i in range(1,n+1):
        ans+=s[-i]
    print(ans)

reverse_words("Hello Python Developer!")