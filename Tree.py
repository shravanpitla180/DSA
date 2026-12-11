'''
Tree-It is a non-linear data structure.
Leaf node:-The Node which doesn't have children.
No edges between root and leaf.

'''
class TreeNode:
    def __init__(self,val,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right

    def preorder(root):
        # preorder=root,left,right
        result= []
        def dfs(node):
            if node is None:
                return
            result.append(node.val)
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return result

    def inorder(root):
        # inorder=left,root,right
        result= []
        def dfs(node):
            if node is None:
                return
            dfs(node.left)
            result.append(node.val)
            dfs(node.right)
        dfs(root)
        return result
    def postorder(root):
        result= []
        def dfs(node):
            if node is None:
                return
            dfs(node.left)
            dfs(node.right)
            result.append(node.val)
        dfs(root)
        return result

root=TreeNode(1)
root.left=TreeNode(2)
root.right=TreeNode(3)
root.left.left=TreeNode(4)
root.left.right=TreeNode(5)
root.right.left=TreeNode(6)
root.right.right=TreeNode(7)
print("Preorder: ", root.preorder())
print("Inorder:  ", root.inorder())
print("Postorder:", root.postorder())
