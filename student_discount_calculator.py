# Student Fee Discount Calculator

origfee = float(input("How much is the student's monthly fee (Afg): "))
disc = float(input("How much discount is given (%): "))

newfee = (1 - disc / 100) * origfee

print(
    "The original fee is {} Afg, and a {}% discount is given to the student. "
    "Therefore, they have to pay only {} Afg.".format(origfee, disc, newfee)
)
