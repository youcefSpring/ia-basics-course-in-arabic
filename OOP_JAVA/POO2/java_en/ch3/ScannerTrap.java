import java.util.Scanner;                           // reads words and numbers

public class ScannerTrap {                          // the program
    public static void main(String[] args) {        // start
        Scanner keyboard = new Scanner(System.in);  // plugged into the keyboard
        System.out.print("Quantity: ");             // question 1
        int n = keyboard.nextInt();                 // reads 3, but leaves the Enter key
        // I throw this Enter away: without this line, the name would be empty
        keyboard.nextLine();
        System.out.print("Full name: ");            // question 2
        String name = keyboard.nextLine();          // the real line
        System.out.println(name + " takes " + n + " bags");  // answer
    }                                               // end of main
}                                                   // end of class ScannerTrap
