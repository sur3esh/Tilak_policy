from django.db import migrations


def load_policies(apps, schema_editor):
    Policy = apps.get_model('members', 'Policy')
    sample = [
        ("Jeevan Anand", "A traditional endowment plan offering protection + savings.", "images/policy_jeevan_anand.jpg"),
        ("Jeevan Umang", "Pension-oriented plan for long-term income after retirement.", "images/policy_jeevan_umang.jpg"),
        ("Term Assurance Plan", "Pure protection term policy with flexible term options.", "images/policy_term.jpg"),
        ("Money Back Plan", "Periodic payouts combined with life cover.", "images/policy_money_back.jpg"),
        ("Child Future Plan", "Plan to secure child's education and future.", "images/policy_child.jpg"),
        ("Health Plus Plan", "Comprehensive health cover with cashless hospitals.", "images/policy_health_plus.jpg"),
        ("Senior Citizen Plan", "Tailored plans for senior citizens with steady payouts.", "images/policy_senior.jpg"),
        ("Critical Illness Cover", "Lump-sum payout on diagnosis of listed conditions.", "images/policy_critical.jpg"),
        ("Family Protection Plan", "Combined life and health cover for the whole family.", "images/policy_family.jpg"),
        ("Investment Linked Plan", "Unit-linked insurance plan with market-linked returns.", "images/policy_investment.jpg"),
        ("Savings Plus Plan", "A savings-oriented plan with guaranteed additions.", "images/policy_savings.jpg"),
        ("Accidental Benefit Rider", "Additional accidental death benefit rider.", "images/policy_accident.jpg"),
        ("Education Secure Plan", "Education funding plan for children.", "images/policy_education.jpg"),
        ("Mortgage Protection", "Term rider to cover outstanding home loans.", "images/policy_mortgage.jpg"),
        ("Wealth Builder", "Long-term wealth accumulation through disciplined saving.", "images/policy_wealth.jpg"),
        ("Income Protector", "Regular income payments on critical events.", "images/policy_income.jpg"),
        ("Retirement Income Plan", "Steady pension after retirement age.", "images/policy_retirement.jpg"),
        ("Short Term Savings", "Flexible short term saving plan for goals.", "images/policy_shortterm.jpg"),
        ("Long Term Growth", "High-return long-term investment linked plan.", "images/policy_longterm.jpg"),
        ("Child Savings Plan", "Monthly contributions for child milestones.", "images/policy_child_savings.jpg"),
        ("Education Plus", "Top-up benefits for higher education.", "images/policy_education_plus.jpg"),
        ("Wealth Protector", "Capital protection with life cover.", "images/policy_protector.jpg"),
        ("Accelerated Term", "Affordable term plan with high cover.", "images/policy_accelerated.jpg"),
        ("Guaranteed Return Plan", "Guaranteed maturity returns for risk-averse investors.", "images/policy_guaranteed.jpg"),
        ("Group Employee Cover", "Group term and health cover for employees.", "images/policy_group.jpg"),
        ("Business Keyman Cover", "Protects business against key-person loss.", "images/policy_keyman.jpg"),
        ("Estate Planner", "Tools to efficiently pass wealth to heirs.", "images/policy_estate.jpg"),
        ("Traveller Shield", "Travel insurance add-on for international trips.", "images/policy_travel.jpg"),
        ("Diabetes Care Plan", "Special cover for diabetes management.", "images/policy_diabetes.jpg"),
        ("Cancer Care Plan", "Focused critical illness cover for cancer.", "images/policy_cancer.jpg"),
    ]

    objs = [Policy(name=name, description=desc, image=img) for (name, desc, img) in sample]
    Policy.objects.bulk_create(objs)


def unload_policies(apps, schema_editor):
    Policy = apps.get_model('members', 'Policy')
    names = [
        "Jeevan Anand", "Jeevan Umang", "Term Assurance Plan", "Money Back Plan", "Child Future Plan",
        "Health Plus Plan", "Senior Citizen Plan", "Critical Illness Cover", "Family Protection Plan", "Investment Linked Plan",
        "Savings Plus Plan", "Accidental Benefit Rider", "Education Secure Plan", "Mortgage Protection", "Wealth Builder",
        "Income Protector", "Retirement Income Plan", "Short Term Savings", "Long Term Growth", "Child Savings Plan",
        "Education Plus", "Wealth Protector", "Accelerated Term", "Guaranteed Return Plan", "Group Employee Cover",
        "Business Keyman Cover", "Estate Planner", "Traveller Shield", "Diabetes Care Plan", "Cancer Care Plan",
    ]
    Policy.objects.filter(name__in=names).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('members', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(load_policies, reverse_code=unload_policies),
    ]
