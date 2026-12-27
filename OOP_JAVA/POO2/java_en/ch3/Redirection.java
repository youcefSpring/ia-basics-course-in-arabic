//! montre=journal.txt
import java.io.FileNotFoundException;              // the possible error
import java.io.PrintStream;                        // the type of System.out

public class Redirection {                         // the program
    public static void main(String[] args) throws FileNotFoundException {  // I warn
        PrintStream screen = System.out;           // I keep the screen in a variable
        System.out.println("1. on the screen");    // normal
        try (PrintStream f = new PrintStream("journal.txt")) {  // a file
            // System.out now writes into the file
            System.setOut(f);
            System.out.println("2. in the file");  // not visible on the screen
        }                                          // end of try
        System.setOut(screen);                     // I put the screen back
        System.out.println("3. on the screen");    // normal
    }                                              // end of main
}                                                  // end of class Redirection
