package shop.service;                                    // the calculations

import java.util.List;                                   // a list
import java.util.Map;                                    // a dictionary
import java.util.TreeMap;                                // a sorted dictionary

public class Analysis {                                  // sales -> useful figures
    private int total = 0;                               // the turnover
    private int count = 0;                               // how many sales
    private final Map<String, Integer> byProduct = new TreeMap<>();  // product -> total

    public Analysis(List<String> lines) {                // the lines of the journal
        for (String l : lines) {                         // each sale
            String[] m = l.split(";");                   // name and amount
            int amount = Integer.parseInt(m[1]);         // text -> integer
            total = total + amount;                      // I add
            count++;                                     // one more sale
            // total of the product
            byProduct.put(m[0], byProduct.getOrDefault(m[0], 0) + amount);
        }                                                // end of for
    }                                                    // end of Analysis

    public int getTotal() {                              // getter
        return total;                                    // the turnover
    }                                                    // end of getTotal

    public double averageCart() {                        // total / count
        return count == 0 ? 0 : (double) total / count;  // never a division by zero
    }                                                    // end of averageCart

    public String best() {                               // the product that earns the most
        String name = "none";                            // nothing at the start
        int max = 0;                                     // nothing at the start
        for (Map.Entry<String, Integer> e : byProduct.entrySet()) {  // each product
            if (e.getValue() > max) {                    // bigger?
                max = e.getValue();                      // new record
                name = e.getKey();                       // and its name
            }                                            // end of if
        }                                                // end of for
        return name;                                     // the winner
    }                                                    // end of best
}                                                        // end of class Analysis
