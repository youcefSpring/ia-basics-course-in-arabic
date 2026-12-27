public class StandardOutput {                         // the program
    public static void main(String[] args) {          // start
        System.out.print("Total: ");                  // without a new line
        System.out.print(1500);                       // stays on the same line
        System.out.println(" DA");                    // with a new line
        System.out.println("Name\tPrice");            // \t: a tab
        System.out.println("He says \"thank you\"");  // \": a quote
        System.err.println("Empty stock");            // the error output
    }                                                 // end of main
}                                                     // end of class StandardOutput
