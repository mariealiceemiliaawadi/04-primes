from math import sqrt

#### Fonction secondaire

import math

def isprime(p):

    if p < 2 : 
        return False
    
    if p == 2 : 
        return True
    
    if p % 2 == 0 :
        return False
    
    for d in range ( 3 , int( math.sqrt(p)+1)) : 
        if p % d == 0 :
            return False
        
    return True
        
            
        


   

#### Fonction principale


def main():

    # vos appels à la fonction secondaire ici
    pass
  


if __name__ == "__main__":
    main()
