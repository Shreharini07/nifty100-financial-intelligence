from django.db import models

class Company(models.Model):
    id = models.CharField(primary_key=True, max_length=20)
    company_name = models.CharField(max_length=200)
    
    class Meta:
        managed = False
        db_table = 'companies'
    
    def __str__(self):
        return self.company_name

class ProfitLoss(models.Model):
    company = models.ForeignKey(Company, on_delete=models.DO_NOTHING, db_column='company_id')
    year = models.CharField(max_length=50)
    sales = models.DecimalField(max_digits=20, decimal_places=2, null=True)
    net_profit = models.DecimalField(max_digits=20, decimal_places=2, null=True)
    opm_percentage = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    
    class Meta:
        managed = False
        db_table = 'profitandloss'

class HealthScore(models.Model):
    company = models.ForeignKey(Company, on_delete=models.DO_NOTHING, db_column='company_id')
    overall_score = models.DecimalField(max_digits=5, decimal_places=2, null=True)
    health_grade = models.CharField(max_length=20)
    
    class Meta:
        managed = False
        db_table = 'health_scores'