import java.io.FileNotFoundException;         // the "file missing" exception
import java.io.FileReader;                    // to read a file

public class Propagation {                    // the program
    public static void main(String[] args) {  // start
        try {                                 // main handles the problem
            open("prices.txt");               // can throw the exception
            System.out.println("Open");       // only if all is well
        } catch (FileNotFoundException e) {   // the exception comes up to here
            System.out.println("File missing: prices.txt");  // answer
        }                                     // end of catch
    }                                         // end of main

    // I warn: it can break
    static void open(String name) throws FileNotFoundException {
        FileReader f = new FileReader(name);  // breaks here: I let it go up
        System.out.println("Reading " + name + " " + (f != null));  // skipped
    }                                         // end of open
}                                             // end of class Propagation
