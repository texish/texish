Imports System.Linq

' What is for sale.
Namespace Shop
    <Serializable>
    Public Class Basket
        Inherits List(Of Item)
        Private ReadOnly rate As Decimal = 1.25D
        Public Const Mask As Integer = &HFF

        Public Function Total(items As List(Of Item)) As Decimal
            If items Is Nothing Then Return 0
            REM each one
            For Each it As Item In items
                Console.WriteLine($"{it.Name} costs {it.Price:F2}")
            Next
            Dim opened = #12/31/2026#
            Return items.Sum(Function(i) i.Price) * rate + 1.5E-3
        End Function

#Region "More"
        Public Property Name As String = "The ""corner"" shop"
        Sub New()
            MyBase.New()
        End Sub
#End Region
    End Class
End Namespace
