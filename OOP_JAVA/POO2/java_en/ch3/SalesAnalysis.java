import java.io.*;                                        // all of java.io
import java.util.*;                                      // ArrayList, TreeMap

// a sales file -> useful figures
public class SalesAnalysis {
    public static void main(String[] args) throws IOException {  // I warn
        ArrayList<Integer> amounts = new ArrayList<>();  // all the sales
        // category -> total, sorted by name
        TreeMap<String, Integer> byCategory = new TreeMap<>();
        try (BufferedReader f = new BufferedReader(new FileReader("sales.csv"))) {  // I open
            String line = f.readLine();                  // first line
            while (line != null) {                       // until the end
                String[] m = line.split(";");            // "Fashion" and "3500"
                int amount = Integer.parseInt(m[1]);     // text -> integer
                amounts.add(amount);                     // I keep the sale
                // old total + sale
                byCategory.put(m[0], byCategory.getOrDefault(m[0], 0) + amount);
                line = f.readLine();                     // next line
            }                                            // end of while
        }                                                // end of try
        double sum = 0;                                  // the turnover
        for (int v : amounts) {                          // each sale
            sum = sum + v;                               // I add
        }                                                // end of for
        double average = sum / amounts.size();           // the average cart
        double squares = 0;                              // sum of the squared gaps
        for (int v : amounts) {                          // second pass
            squares = squares + (v - average) * (v - average);  // the gap, squared
        }                                                // end of for
        // three figures
        System.out.printf("Total %.0f, average %.0f%n", sum, average);  // two figures
        System.out.println("Maximum " + Collections.max(amounts));  // the biggest sale
        // the spread
        System.out.printf("Standard deviation: %.2f%n", Math.sqrt(squares / amounts.size()));
        System.out.println(byCategory);                  // the totals
    }                                                    // end of main
}                                                        // end of class SalesAnalysis
