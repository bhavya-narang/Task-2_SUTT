import csv
from django.core.exceptions import ValidationError
from rides.models import Cab, Destination

from django.core.management.base import BaseCommand


class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument("path")

    def handle(self, *args, **options):
        with open(options["path"]) as file:
            for row in csv.DictReader(file):
                destination, _ = Destination.objects.get_or_create(name=row["destination"])
                cab = Cab(
                    driver_name=row["driver_name"],
                    destination=destination,
                    date=row["date"],
                    time_slot=row["time_slot"],
                    seats=row["seats"],
                    fare=row["fare"],
                )
                try:
                    cab.full_clean()
                    if Cab.objects.filter(
                        driver_name=cab.driver_name,
                        destination=cab.destination,
                        date=cab.date,
                        time_slot=cab.time_slot,
                    ).exists():
                        print("Already there", cab.driver_name)
                    else:
                        cab.save()
                        print("Added", cab.driver_name)
                except ValidationError as error:
                    print("Skipped", cab.driver_name, error.messages)