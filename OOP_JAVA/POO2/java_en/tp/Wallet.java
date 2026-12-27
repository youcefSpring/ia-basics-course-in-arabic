public class Wallet {                                   // the program
    public static void main(String[] args) {            // start
        Balance client = new Balance(10000);            // 10000 DA on the site
        String[] purchases = { "3000", "abc", "-5", "9000", "2000" };  // five purchases
        for (String d : purchases) {                    // each purchase
            try {                                       // one net per purchase
                int amount = Integer.parseInt(d);       // text -> integer
                client.pay(amount);                     // can throw two exceptions
                System.out.println(d + ": payment accepted");  // all is well
            } catch (NumberFormatException e) {         // it is not a number
                System.out.println(d + ": type a number");  // answer 1
            } catch (IllegalArgumentException e) {      // the parent: after the child
                System.out.println(d + ": " + e.getMessage());  // answer 2
            } catch (InsufficientBalanceException e) {  // rule of the site
                System.out.println(d + ": missing " + e.getMissing() + " DA");  // answer 3
            } finally {                                 // in all cases
                System.out.println("  receipt sent, balance " + client.getBalance());  // always
            }                                           // end of finally
        }                                               // end of for
    }                                                   // end of main
}                                                       // end of class Wallet

class InsufficientBalanceException extends Exception {  // checked
    private final int missing;                          // how much is missing

    InsufficientBalanceException(int missing) {         // constructor
        super("Balance too low");                       // the message
        this.missing = missing;                         // keeps the number
    }                                                   // end of InsufficientBalanceException

    int getMissing() {                                  // getter
        return missing;                                 // returns the number
    }                                                   // end of getMissing
}                                                       // end of class

class Balance {                                         // the wallet
    private int balance;                                // hidden

    Balance(int balance) {                              // constructor
        this.balance = balance;                         // fills the balance
    }                                                   // end of Balance

    int getBalance() {                                  // getter
        return balance;                                 // returns the balance
    }                                                   // end of getBalance

    void pay(int amount) throws InsufficientBalanceException {  // I warn
        if (amount <= 0) {                              // absurd amount
            throw new IllegalArgumentException("amount refused");  // typing mistake
        }                                               // end of if
        if (amount > balance) {                         // not enough money
            throw new InsufficientBalanceException(amount - balance);  // business rule
        }                                               // end of if
        balance = balance - amount;                     // the payment
    }                                                   // end of pay
}                                                       // end of class Balance
