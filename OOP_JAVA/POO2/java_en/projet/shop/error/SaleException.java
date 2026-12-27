package shop.error;                             // the business errors

public class SaleException extends Exception {  // checked: we must handle it
    public SaleException(String message) {      // constructor
        super(message);                         // stored by the parent
    }                                           // end of SaleException
}                                               // end of class SaleException
