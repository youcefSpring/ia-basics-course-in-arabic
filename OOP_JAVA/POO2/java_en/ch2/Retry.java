import java.io.IOException;                               // network or file error

public class Retry {                                      // the program
    private static int calls = 0;                         // how many times we called

    public static void main(String[] args) {              // start
        for (int attempt = 1; attempt <= 3; attempt++) {  // three attempts at most
            try {                                         // I try
                System.out.println("Answer: " + ask());   // can break
                break;                                    // it worked: I stop the loop
            } catch (IOException e) {                     // the network is down
                System.out.println("Attempt " + attempt + ": " + e.getMessage());  // again
            }                                             // end of catch
        }                                                 // end of for
    }                                                     // end of main

    // imitates a far AI model: the first two calls fail
    static String ask() throws IOException {
        calls++;                                          // one more call
        if (calls < 3) {                                  // calls 1 and 2
            throw new IOException("network down");        // simulated failure
        }                                                 // end of if
        return "Your parcel arrives tomorrow.";           // call 3: it works
    }                                                     // end of ask
}                                                         // end of class Retry
