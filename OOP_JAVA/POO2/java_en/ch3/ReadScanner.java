import java.util.Scanner;                            // reads words and numbers

public class ReadScanner {                           // the program
    public static void main(String[] args) {         // start
        Scanner keyboard = new Scanner(System.in);   // plugged into the keyboard
        System.out.print("Item: ");                  // question 1
        String name = keyboard.nextLine();           // the whole line
        System.out.print("Quantity: ");              // question 2
        while (!keyboard.hasNextInt()) {             // the next thing is NOT an integer?
            keyboard.nextLine();                     // I throw away the bad line
            System.out.print("A number, please: ");  // I ask again
        }                                            // end of while
        int n = keyboard.nextInt();                  // I read the integer
        System.out.println(n + " x " + name);        // answer
    }                                                // end of main
}                                                    // end of class ReadScanner
