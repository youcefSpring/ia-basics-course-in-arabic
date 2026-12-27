import java.io.IOException;                             // disk problem
import java.nio.file.*;                                 // Path, Files
import java.util.*;                                     // List, Map, TreeMap
import java.util.stream.Collectors;                     // the ways to group

public class ModernAnalysis {                           // the program
    record Sale(String category, int amount) { }        // a line of the file

    public static void main(String[] args) throws IOException {  // I warn
        // the lines pass one by one
        List<Sale> sales = Files.readAllLines(Path.of("sales.csv")).stream()
                .map(line -> line.split(";"))           // cuts at the semicolon
                .map(m -> new Sale(m[0], Integer.parseInt(m[1])))  // makes a sale
                .toList();                              // puts everything in a list
        int total = sales.stream().mapToInt(Sale::amount).sum();  // adds up the amounts
        System.out.println("Total " + total);           // the turnover
        // keeps, then counts
        long bigOnes = sales.stream().filter(v -> v.amount() >= 3000).count();
        System.out.println("Sales of 3000 DA or more: " + bigOnes);  // how many?
        Map<String, Integer> byCategory = sales.stream().collect(  // groups
                Collectors.groupingBy(Sale::category, TreeMap::new,  // by category, sorted
                Collectors.summingInt(Sale::amount)));  // and adds up
        System.out.println(byCategory);                 // the totals
    }                                                   // end of main
}                                                       // end of class ModernAnalysis
