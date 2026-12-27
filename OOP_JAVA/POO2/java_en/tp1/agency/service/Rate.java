package agency.service;                   // another folder

import agency.model.Parcel;               // I fetch Parcel

public class Rate {                       // the price calculation
    public int price(Parcel c) {          // 400 DA + 50 DA per kilo
        return 400 + 50 * c.getWeight();  // the getter is public: allowed
    }                                     // end of price
}                                         // end of class Rate
