import sklearn
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score,classification_report,confusion_matrix

print("scikit-learn version:",sklearn.__version__)

  #load dataset
iris = load_iris()
x = iris.data
y = iris.target
print("first 5 rows of features:\n",x[:5])

 #test split
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

 #KNN
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(x_train,y_train)
y_pred_knn = knn.predict(x_test)

  #KNN evaluation
acc_knn = accuracy_score(y_test,y_pred_knn)
print("KNN acuracy:",acc_knn)
print("KNN classification report:\n",classification_report(y_test,y_pred_knn))

 #naive bayes
nb = GaussianNB()
nb.fit(x_train,y_train)
y_pred_nb = nb.predict(x_test)

#naive bayes evaluation
acc_nb = accuracy_score(y_test,y_pred_nb)
print("naive bayes accuracy:",acc_nb)
print("naive bayes confusion matrix:\n",confusion_matrix(y_test,y_pred_nb))


