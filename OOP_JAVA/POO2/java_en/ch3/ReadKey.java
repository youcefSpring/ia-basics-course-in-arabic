import java.io.IOException;                            // System.in.read can fail

public class ReadKey {                                 // the program
    public static void main(String[] args) throws IOException {  // I warn
        System.out.print("Type y or n: ");             // the question
        int code = System.in.read();                   // reads ONE byte: a number
        System.out.println("Number: " + code);         // the code of the letter
        System.out.println("Letter: " + (char) code);  // (char): number -> letter
    }                                                  // end of main
}                                                      // end of class ReadKey
