import math
import argparse

class goldbach:
    """ Find goldbach pairs for an even number where sieve of eratosthenes algorithm is used to
    find primes which is stored in the list once 
    """
   
    def __init__(self, limit):
        """Builds the list for primes upto limit and stores them """
        if limit < 2:
            raise ValueError("limit must be at least 2")

        self.limit = limit
        self.primes = self.sieve_of_e(limit)

    def sieve_of_e(self, n):
        """Returns a set of all the found primes till n """
        primes=[True]*(n+1)
        primes[0]=primes[1]=False
        
        for i in range(2, int(math.sqrt(n))+1):
             for j in range(i,n//i+1):
                primes[i*j]=False
        
        primeset=set()
        for i,prime in enumerate(primes):
              if prime:
                primeset.add(i)
        
        return primeset
    
    def pairs(self, n):
        """Return a list of (a, b) prime pairs where a + b = n"""
        if n <= 2 or n % 2 != 0:
           raise ValueError("n must be an even number greater than 2")
        if n > self.limit:
            raise ValueError(f"n must not exceed the limit of {self.limit}")
    
       
        found=[]
        for i in range(2, n//2+1):
            if i in self.primes and (n-i) in self.primes:
                found.append((i,n-i))

        return found

def display_result(n, found):
    """"Prints the pairs found in a readable form"""
    print(f"Goldbach pairs for {n}:")
    for pair in found:
        a, b = pair
        print(f"  {a} + {b} = {n}")

    print(f"Found {len(found)} pair(s).")

def main():
    """Read the number from the command line and print its Goldbach pairs."""
    parser=argparse.ArgumentParser(description="Find Goldbach pairs for an even number")
    parser.add_argument("number", type=int, help="An even number greater than 2")
    args = parser.parse_args()
    n=args.number
    try:
        g = goldbach(n)
        found = g.pairs(n)
        display_result(n, found)
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()





