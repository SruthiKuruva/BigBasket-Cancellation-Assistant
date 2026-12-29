# \# Data Cleaning Report

# 

# \## 1. Dataset Overview

# 

# The original synthetic BigBasket dataset contains 1,621 raw rows.

# 

# The dataset covers orders from 1 August 2026 to 30 November 2026.

# 

# The generated database contains 9 stores and 420 customers.

# 

# \## 2. Data Quality Issue Log

# 

# | Issue | Count | Treatment |

# |---|---:|---|

# | Duplicate extra order IDs | 21 | Removed duplicate rows |

# | Blank order values | 6 | Quarantined |

# | Negative order values | 5 | Quarantined |

# | Unusually high order values | 2 | Quarantined |

# | Invalid ratings (0 or 6) | 9 | Converted to missing |

# | City spelling variations | Multiple | Standardized |

# | Status spelling variations | Multiple | Standardized |

# | Blank customer IDs | 54 clean orders | Preserved as unregistered |

# 

# \## 3. Cleaning Rules and Formulas

# 

# 1\. \*\*Duplicate removal:\*\*

# 

# &#x20;  Keep the first occurrence of each `order\_id`.

# 

# &#x20;  Formula: Duplicate extra rows = Raw rows - Unique order IDs.

# 

# 2\. \*\*Order value:\*\*

# 

# &#x20;  Remove the rupee symbol and commas before numeric conversion.

# 

# &#x20;  Formula: Clean order value = Numeric value after removing formatting.

# 

# 3\. \*\*Quarantine:\*\*

# 

# &#x20;  Quarantine blank, negative and unusually high order values.

# 

# &#x20;  Formula: Quarantined rows = 6 + 5 + 2 = 13.

# 

# 4\. \*\*City standardization:\*\*

# 

# &#x20;  Hyderabad, Hyd and other verified Hyderabad variations are mapped to Hyderabad.

# 

# &#x20;  Vizag and Visakhapatnam variants are mapped to Visakhapatnam.

# 

# &#x20;  Vijayawada spelling variations are mapped to Vijayawada.

# 

# &#x20;  Guntur and Warangal variants are standardized.

# 

# 5\. \*\*Status standardization:\*\*

# 

# &#x20;  Delivered variations become `delivered`.

# 

# &#x20;  Cancelled, Canceled and capitalization variations become `cancelled`.

# 

# 6\. \*\*Rating validation:\*\*

# 

# &#x20;  Ratings must be between 1 and 5.

# 

# &#x20;  Invalid ratings are converted to missing values; orders are retained.

# 

# 7\. \*\*Customer IDs:\*\*

# 

# &#x20;  Blank customer IDs are retained and treated as unregistered orders.

# 

# \### City Mapping Verification

# 

# The following city labels were observed in the raw CSV and standardized during cleaning.

# 

# | Raw city label | Standardized city |

# |---|---|

# | Hyderabad | Hyderabad |

# | HYDERABAD | Hyderabad |

# | hyderabad | Hyderabad |

# | Hyderbad | Hyderabad |

# | Hyd | Hyderabad |

# | Visakhapatnam | Visakhapatnam |

# | VISAKHAPATNAM | Visakhapatnam |

# | visakhapatnam | Visakhapatnam |

# | Vizag | Visakhapatnam |

# | Vijayawada | Vijayawada |

# | VIJAYAWADA | Vijayawada |

# | vijayawada | Vijayawada |

# | Guntur | Guntur |

# 

# Warangal does not appear as an order-city value in the raw CSV. Warangal Hanamkonda is a store with zero orders.

# 

# The standardized city totals reconcile to 1,587 clean orders: 1,425 delivered and 162 cancelled.

# \## 4. Before and After Validation

# 

# | Validation | Before cleaning | After cleaning |

# |---|---:|---:|

# | Raw data rows | 1,621 | 1,587 |

# | Unique order IDs | 1,600 | 1,587 |

# | Numeric order values after parsing | 1,615 | 1,587 |

# | Nonblank order values (COUNTA) | 1,615 | 1,587 |

# | Negative order values | 5 | 0 |

# | Blank order values | 6 | 0 |

# | Unusually high values | 2 | 0 |

# | Duplicate extra rows | 21 | 0 |

# | Invalid ratings | 9 | 0 |

# 

# Note: COUNT refers to numeric order values after parsing the raw currency-formatted text. COUNTA refers to nonblank order-value cells.

# 

# \## 5. Reconciliation

# 

# Raw rows = 1,621

# 

# Duplicate extra rows removed = 21

# 

# Quarantined rows = 13

# 

# Clean rows = 1,587

# 

# Reconciliation formula:

# 

# 1,621 - 21 - 13 = 1,587

# 

# Difference = 0.

# 

# \## 6. Control Totals

# 

# | Measure | Result |

# |---|---:|

# | Total clean orders | 1,587 |

# | Delivered orders | 1,425 |

# | Cancelled orders | 162 |

# | Cancellation rate | 10.2% |

# | Delivered revenue | INR 1,249,809 |

# | Mean order value | INR 871.64 |

# | Median order value | INR 596 |

# 

# Formula:

# 

# Cancellation rate = (Cancelled orders / Total orders) x 100

# 

# = (162 / 1,587) x 100 = 10.2%

# 

# Mean order value = Sum of clean order values / Number of clean orders.

# 

# Median order value = Middle value after sorting all clean order values.

# 

# Delivered revenue = Sum of order values for delivered orders.

# 

# \## 7. City-Wise Status Summary

# 

# | City | Delivered | Cancelled |

# |---|---:|---:|

# | Hyderabad | 575 | 68 |

# | Vijayawada | 346 | 41 |

# | Visakhapatnam | 501 | 50 |

# | Guntur | 3 | 3 |

# | Warangal | 0 | 0 |

# 

# Warangal has no orders. Its cancellation rate is undefined, not zero.

# 

# \## 8. Limitations

# 

# \- The data is synthetic, not actual BigBasket operational data.

# \- Cancelled orders have no delivery dates.

# \- Missing customer IDs prevent channel attribution for some orders.

# \- Small store samples should not be used for reliable store rankings.

# \- The dataset only covers August to November 2026.

# 

