import java.util.ArrayList;                       // a list
import java.util.HashMap;                         // a dictionary: key -> value
import java.util.List;                            // the contract of lists

public class UtilTools {                          // the program
    public static void main(String[] args) {      // start
        // a list we can change
        List<String> cities = new ArrayList<>(List.of("Oran", "Alger", "Batna"));
        cities.sort(null);                        // null: the normal order, alphabetical
        System.out.println(cities + " " + cities.size());  // the list, its size
        HashMap<String, Integer> stock = new HashMap<>();  // product -> quantity
        stock.put("Mouse", 12);                   // stores 12 under "Mouse"
        stock.put("Mouse", 11);                   // same key: replaces
        System.out.println(stock.get("Mouse"));   // reads the value
        System.out.println(stock.get("Screen"));  // missing key: null
        System.out.println(stock.getOrDefault("Screen", 0));  // missing key: 0
    }                                             // end of main
}                                                 // end of class UtilTools
