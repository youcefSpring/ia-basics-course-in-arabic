import java.util.ArrayList;                             // a list

public class E01 {                                      // the program
    public static void main(String[] args) {            // start
        ArrayList<Book> books = new ArrayList<>();      // the shelf
        books.add(new Book("Easy Java", 1800));         // first book
        books.add(new EBook("Java as PDF", 1800));      // second: digital version
        int total = 0;                                  // the sum
        for (Book l : books) {                          // each book
            System.out.println(l.title + ": " + l.price() + " DA");  // its own price
            total = total + l.price();                  // I add
        }                                               // end of for
        System.out.println("Total: " + total + " DA");  // 1800 + 900
    }                                                   // end of main
}                                                       // end of class E01

class Book {                                            // the parent
    protected String title;                             // the title
    protected int price;                                // the basic price

    Book(String title, int price) {                     // constructor
        this.title = title;                             // fills the title
        this.price = price;                             // fills the price
    }                                                   // end of Book

    int price() {                                       // the price to pay
        return price;                                   // the basic price
    }                                                   // end of price
}                                                       // end of class Book

class EBook extends Book {                              // the child
    EBook(String title, int price) {                    // constructor
        super(title, price);                            // the parent fills
    }                                                   // end of EBook

    @Override                                           // I replace the inherited method
    int price() {                                       // other answer
        return price / 2;                               // half price: no paper
    }                                                   // end of price
}                                                       // end of class EBook
