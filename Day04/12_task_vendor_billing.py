# Task: vendor enrollment and append-only billing history with GST.
from datetime import datetime
from pathlib import Path
LOG = Path(__file__).resolve().parent / 'product_info.log'
class ProductTest:
    def __init__(self, vendor_name, vendor_gst):
        self.vendor_name, self.vendor_gst = vendor_name, vendor_gst
        print(f'Vendor - {vendor_name} Enrollment is Done')
    def billing(self, product_name, cost=0.0, qty=0):
        total = cost * qty
        tax = total * 0.18
        gross = total + tax
        with LOG.open('a', encoding='utf-8') as out:
            out.write(f'Vendor:{self.vendor_name}\tGST:{self.vendor_gst}\t')
            out.write(f'Product:{product_name}\tBillingCost(include GST):{gross:.2f}\t')
            out.write(f'Billing date:{datetime.now().astimezone().isoformat(timespec="seconds")}\n')
        print(f'{self.vendor_name}: {product_name}, qty={qty}, total incl. GST={gross:.2f}')
v1 = ProductTest('KLabs', 'GST123')
v1.billing('switch', 1000, 3)
v1.billing('router', 1250.32, 6)
v1.billing('SANdevices', 5000, 2)
v2 = ProductTest('KeySights', 'GST423')
v2.billing('router', 500, 8)
v1.billing('pX', 4000, 7)
v2.billing('SANdevices', 3500, 5)
print('Appended billing history to', LOG.name)
# GST 18% is the training example's assumed rate, not tax advice.
