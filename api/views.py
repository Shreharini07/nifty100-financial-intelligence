from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db import connection

# API endpoint to get all companies
@api_view(['GET'])
def get_companies(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT id, company_name FROM companies ORDER BY company_name")
        rows = cursor.fetchall()
    companies = [{'id': row[0], 'company_name': row[1]} for row in rows]
    return Response(companies)

# API endpoint to get company details
@api_view(['GET'])
def get_company_detail(request, company_id):
    try:
        with connection.cursor() as cursor:
            # Get company name
            cursor.execute("SELECT id, company_name FROM companies WHERE id = %s", [company_id])
            company_row = cursor.fetchone()
            
            if not company_row:
                return Response({'error': 'Company not found'}, status=404)
            
            # Get financial data (last 5 years)
            cursor.execute("""
                SELECT year, sales, net_profit, opm_percentage 
                FROM profitandloss 
                WHERE company_id = %s 
                AND sales IS NOT NULL
                ORDER BY year DESC 
                LIMIT 5
            """, [company_id])
            financial_rows = cursor.fetchall()
            
            # Get health score
            cursor.execute("""
                SELECT overall_score, health_grade 
                FROM health_scores 
                WHERE company_id = %s
            """, [company_id])
            health_row = cursor.fetchone()
        
        data = {
            'company': {
                'id': company_row[0],
                'name': company_row[1]
            },
            'financials': [
                {
                    'year': row[0],
                    'sales': float(row[1]) if row[1] else None,
                    'net_profit': float(row[2]) if row[2] else None,
                    'margin': float(row[3]) if row[3] else None
                } for row in financial_rows
            ],
            'health_score': {
                'score': float(health_row[0]) if health_row and health_row[0] else None,
                'grade': health_row[1] if health_row else 'Not Rated'
            }
        }
        return Response(data)
    except Exception as e:
        return Response({'error': str(e)}, status=500)

# Web page views
def home(request):
    return render(request, 'home.html')

def company_detail(request, company_id):
    return render(request, 'company_detail.html', {'company_id': company_id})