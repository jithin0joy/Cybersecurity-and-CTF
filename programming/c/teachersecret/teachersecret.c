#include <stdio.h>
#include<string.h>


int main()
{
    int nokeywords,i,j,result,sum;

    scanf("%d",&nokeywords);
    getchar();
 
    char keywords[500];
    int marks[nokeywords];
    char ans[500];
    char cpy[500];

    fgets(keywords, sizeof(keywords), stdin);
    strtok(keywords, "\n");
    char *token;
    
    for ( i = 0; i < nokeywords; i++)
    {
        scanf("%d",&marks[i]);
    }
    getchar();
    fgets(ans,500,stdin);
    strtok(ans, "\n");

    char *rest = ans;
    sum = 0;
    while ((token = strtok_r(rest, " ", &rest))) 
	{
        j = 0;
        strcpy(cpy,keywords);
        char *key = strtok(cpy," ");
        while(key != NULL)
        {
            result = strcmp(key,token);
            if (result == 0)
            {
                sum += marks[j];
                break;
            } 
            key = strtok(NULL, " ");
            j++;
        }
	}

    printf("%d",sum);
    return 0; 
}