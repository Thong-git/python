# from django.core.management.base import BaseCommand
# from faker import Faker
# from datetime import datetime, timedelta
# import random
# from mytask1.models import Task, Category, Tag

# class Command(BaseCommand):
#     help = 'Seed task data with Faker'

#     def handle(self, *args, **options):
#         fake = Faker()
#         categories = Category.objects.all()
#         tags = Tag.objects.all()

#         for _ in range(20):
#             task = Task.objects.create(
#                 name=fake.sentence(nb_words=4),
#                 note=fake.paragraph(nb_sentences=3),
#                 due_date=fake.future_date(end_date='+30d'),
#                 category=random.choice(categories)
#             )
            
#             num_tags = random.randint(1, 3)
#             task.tag.set(random.sample(list(tags), num_tags))
            
#             self.stdout.write(self.style.SUCCESS(f'Created: {task.name}'))
        
#         self.stdout.write(self.style.SUCCESS(f'Created {Task.objects.count()} tasks'))

# ======================================================================================

from django.core.management.base import BaseCommand
from faker import Faker
from datetime import datetime, timedelta
import random
from mytask.models import Task, Category, Tag

class Command(BaseCommand):
    help = 'Seed task data with Faker into specified database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--database',
            default='default',
            help='Specify which database to seed (default: "default")',
        )

    def handle(self, *args, **options):
        fake = Faker()
        db_alias = options['database']
        
        self.stdout.write(f"Seeding data into '{db_alias}' database...")
        
        # Get objects using the specified database
        categories = Category.objects.using(db_alias).all()
        tags = Tag.objects.using(db_alias).all()

        created_count = 0
        
        for _ in range(30):
            task = Task.objects.using(db_alias).create(
                name=fake.sentence(nb_words=4),
                note=fake.paragraph(nb_sentences=3),
                due_date=fake.future_date(end_date='+30d'),
                category=random.choice(list(categories))
            )
            
            num_tags = random.randint(1, 3)
            task.tag.set(random.sample(list(tags), num_tags))
            
            created_count += 1
            self.stdout.write(self.style.SUCCESS(f'Created in {db_alias}: {task.name}'))
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {created_count} tasks in {db_alias} database. '
                f'Total tasks now: {Task.objects.using(db_alias).count()}'
            )
        )