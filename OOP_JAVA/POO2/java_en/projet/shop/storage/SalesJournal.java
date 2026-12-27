package shop.storage;                                // keep the data

import java.io.*;                                    // the streams
import java.util.ArrayList;                          // a list
import java.util.List;                               // its contract

// one line per sale: the data to analyze
public class SalesJournal {
    private final String file;                       // where to write

    public SalesJournal(String file) {               // constructor
        this.file = file;                            // the name of the file
    }                                                // end of SalesJournal

    public void write(String name, int amount) throws IOException {  // after each sale
        // true: after the rest
        try (PrintWriter out = new PrintWriter(new FileWriter(file, true))) {
            out.println(name + ";" + amount);        // example: Bag;10500
        }                                            // end of try
    }                                                // end of write

    public List<String> read() throws IOException {  // all the lines
        List<String> lines = new ArrayList<>();      // empty at the start
        if (new File(file).exists()) {               // missing at the first run
            // closes alone
            try (BufferedReader in = new BufferedReader(new FileReader(file))) {
                String line = in.readLine();         // first line
                while (line != null) {               // until the end
                    lines.add(line);                 // I keep it
                    line = in.readLine();            // next line
                }                                    // end of while
            }                                        // end of try
        }                                            // end of if
        return lines;                                // the list
    }                                                // end of read
}                                                    // end of class SalesJournal
