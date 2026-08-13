from ctsc.metrics import initialize_all_vendor_metrics

vendors = initialize_all_vendor_metrics()

print(vendors.keys())